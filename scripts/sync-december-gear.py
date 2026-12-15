#!/usr/bin/env python3
"""Cache 2026-12 Helldrivers and Desert Legionnaires equipment artwork.

Source: community API based on The Helldivers Wiki.
The API can lag the release of an item: missing artwork is deliberately omitted
and HD2Lab falls back to its built-in vector symbols. Re-run manually later to
pick up newly published images.
"""
from __future__ import annotations

import json
import re
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import urljoin, urlparse
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://helldivers-api.dionatha.com.br"
OUTPUT = ROOT / "assets" / "december"
ARMOR_OUTPUT = ROOT / "assets" / "armor"
USER_AGENT = "HD2Lab-December-Asset-Sync/1.0"
ITEMS = {
    "armor": {
        "KDM-763 Pacesetter": "armor-kdm763pacesetter",
        "KDM-73 Dragoon": "armor-kdm73dragoon",
        "PS-26 Death Commando": "armor-ps26deathcommando",
        "PS-01 Interplanetary Soldier": "armor-ps01interplanetarysoldier",
    },
    "weapons": {
        "LAS-22 Shear": "primary-las22shear",
        "CE-96 Lasgun": "primary-ce96lasgun",
        "CQC-63 Crysknife": "secondary-cqc63crysknife",
        "BE-3 Hive": "throwable-be3hive",
    },
    "boosters": {
        "FRV Support: Gunner": "booster-frvsupportgunner",
        "FRV Support: Incinerator": "booster-frvsupportincinerator",
        "FRV Support: Supply": "booster-frvsupportsupply",
    },
    "stratagems": {
        "BOM-30 Stone Burner": "strat-bom30stoneburner",
        "DI-2 Shield Piercer": "strat-di2shieldpiercer",
    },
}


def download(url: str) -> bytes:
    last_error = None
    for attempt in range(3):
        try:
            request = Request(url, headers={"User-Agent": USER_AGENT, "Accept": "*/*"})
            with urlopen(request, timeout=35) as response:
                return response.read()
        except Exception as exc:
            last_error = exc
            time.sleep(attempt + 1)
    raise RuntimeError(f"Fetch failed: {url}, {last_error}")


def validated_image(source: str, group: str) -> bytes:
    url = urljoin(BASE, source)
    parsed = urlparse(url)
    if parsed.scheme != "https" or parsed.netloc != urlparse(BASE).netloc:
        raise ValueError(f"Unsafe image origin: {url}")
    if not parsed.path.startswith(f"/images/v1/{group}/") or not parsed.path.endswith(".webp"):
        raise ValueError(f"Unexpected asset path: {url}")
    content = download(url)
    if len(content) < 64 or content[:4] != b"RIFF" or content[8:12] != b"WEBP":
        raise ValueError(f"Invalid WebP image: {url}")
    return content


def write_one(item_id: str, group: str, source: str) -> tuple[str, str]:
    if not re.fullmatch(r"[a-z0-9_-]+", item_id):
        raise ValueError(f"Invalid item ID: {item_id}")
    target = ARMOR_OUTPUT if group == "armors" else OUTPUT
    target.mkdir(parents=True, exist_ok=True)
    filename = item_id + ".webp"
    content = validated_image(source, group)
    (target / filename).write_bytes(content)
    return item_id, filename


def main() -> None:
    catalog = (ROOT / "december-gear.js").read_text(encoding="utf-8")
    for group in ITEMS.values():
        for item_id in group.values():
            if item_id not in catalog:
                raise RuntimeError("Artwork ID missing from December catalog: " + item_id)

    data = {}
    version = None
    for group in ITEMS:
        api_group = "armors" if group == "armor" else group
        response = json.loads(download(BASE + "/v1/" + api_group + ".json"))
        data[group] = {entry["name"]: entry for entry in response.get("data", [])}
        version = response.get("meta", {}).get("dataVersion", version)

    work = []
    missing = []
    for group, requested in ITEMS.items():
        for name, item_id in requested.items():
            item = data[group].get(name)
            image = (item or {}).get("image") or {}
            if not image.get("url"):
                missing.append(name)
                continue
            # Keep the original wiki-based identification to avoid wrong costumes.
            work.append((item_id, "armors" if group == "armor" else group, image["url"]))

    success = {}
    errors = []
    with ThreadPoolExecutor(max_workers=5) as pool:
        jobs = {pool.submit(write_one, *row): row[0] for row in work}
        for task in as_completed(jobs):
            try:
                item_id, filename = task.result()
                success[item_id] = filename
            except Exception as exc:
                errors.append(f"{jobs[task]}: {exc}")

    if len(success) < 8:
        raise RuntimeError(f"Only {len(success)} artwork files were retrieved; " + "; ".join(errors))

    current = ROOT / "assets" / "armor" / "manifest.json"
    manifest = json.loads(current.read_text(encoding="utf-8"))
    for item_id, filename in success.items():
        if item_id.startswith("armor-"):
            manifest["images"][item_id] = filename
    manifest["images"] = dict(sorted(manifest["images"].items()))
    manifest["sourceVersion"] = version
    manifest["unmatchedArmor"] = [
        name for name in manifest.get("unmatchedArmor", [])
        if name not in ITEMS["armor"]
    ]
    manifest["failedDownloads"] = [
        failure for failure in manifest.get("failedDownloads", [])
        if not any(name in failure for name in ITEMS["armor"])
    ]
    current.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
                       encoding="utf-8")

    OUTPUT.mkdir(parents=True, exist_ok=True)
    # Armor uses assets/armor/manifest.json; every other category uses this map.
    artwork = {
        "source": BASE,
        "sourceVersion": version,
        "images": dict(sorted(
            (item_id, filename) for item_id, filename in success.items()
            if not item_id.startswith("armor-")
        )),
        "notYetPublished": missing,
        "failedDownloads": errors,
    }
    (OUTPUT / "manifest.json").write_text(
        json.dumps(artwork, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Cached {len(success)} of {sum(map(len, ITEMS.values()))} new gear renders.")
    print(f"Armor coverage: {len(manifest['images'])} locally cached.")
    if missing:
        print("Upstream art not yet published: " + ", ".join(missing))
    if errors:
        print("Asset errors: " + "; ".join(errors))


if __name__ == "__main__":
    main()
