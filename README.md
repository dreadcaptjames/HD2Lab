# HD2Lab

### HELLDIVER // SYNERGY LAB

**Build your loadout. Test the synergy. Dive with a plan—or embrace the chaos.**

HD2Lab is an unofficial **Helldivers 2 loadout builder and tactical synergy planner**. It helps players put together a complete kit, see how its equipment complements (or conflicts with) other selections, and judge whether the build suits the enemies and mission ahead.

The goal isn't to tell every Helldiver to use the same “best” loadout. It's to make experimenting with different weapons, armor, boosters, and stratagems more useful—and a lot more fun.

## In-game stratagem artwork

The original **95 stratagems** retain their individually matched, locally hosted in-game-style SVG symbols. Two **Desert Legionnaires** stratagems—BOM-30 Stone Burner and DI-2 Shield Piercer—bring the selectable total to **97**. The December asset cache provides matching artwork where the source has published it; otherwise the builder and PDF use a fallback symbol.

**Art credit:** Stratagem SVG illustrations are sourced from [nvigneux's Helldivers 2 Stratagems icons collection](https://github.com/nvigneux/Helldivers-2-Stratagems-icons-svg), which invites community use. These are community-maintained recreations of the in-game icon designs, not official images supplied by Arrowhead. HELLDIVERS 2 names, graphics, and trademarks remain with their respective owners. HD2Lab remains an unofficial fan project.

## Weapon and throwable artwork

The equipment catalog now contains **111 selectable personal weapons and throwables**: **59 primary weapons**, **27 secondary weapons**, and **25 throwables**. The original 107 inventory renders remain locally hosted. December's LAS-22 Shear, CE-96 Lasgun, CQC-63 Crysknife and BE-3 Hive are individually cataloged; corresponding source artwork appears in the picker, equipped slots and PDFs when available, with a safe vector fallback for as-yet-unpublished art.

**Art credit:** Community-maintained equipment renders are sourced from [Democracy++](https://github.com/AdamLassiter/democracy-plusplus). Images and game names belong to their respective owners; HD2Lab is an unofficial fan project and not affiliated with Arrowhead or Sony.

## In-game booster artwork

All **23 boosters** are selectable, including **FRV Support: Gunner, Incinerator and Supply** from Helldrivers. The original 20 boosters retain their locally hosted icons. The new FRV booster symbols are cached as WebP artwork when available, with fallback graphics; these boosters grant squad-shared FRV call-ins **without occupying a normal stratagem slot**.

**Art credit:** Booster artwork is sourced from [Democracy++](https://github.com/AdamLassiter/democracy-plusplus), which mirrors artwork traced by contributors to [the Helldivers Wiki](https://helldivers.wiki.gg/wiki/Boosters). HD2Lab remains an unofficial fan project; game artwork and trademarks belong to Arrowhead Game Studios and its licensors.

## Authentic body armor artwork

The **117 selectable body armors** are matched to their individual Helldivers 2 armor-set renders (not generic category silhouettes). The armor picker and equipped armor slot use full-suit thumbnails, and the chosen armor is also rendered in the PDF dossier when available. The original armor/passive symbol remains as a graceful fallback when an image is unavailable.

All **117 armor renders**, including the four December 2026 sets, are now locally cached in `assets/armor/`. The December assets are refreshed via `scripts/sync-december-gear.py` and its GitHub Actions workflow. If local art is missing, the picker uses a wiki-backed image when available or its original category icon. To refresh the images later, run `python scripts/sync-armor-artwork.py` or manually run the **Cache real armor artwork** workflow. The site prefers locally hosted WebP renders; while the cache is being populated or if an entry is missing, it can resolve images from the public CORS-enabled community API. This preserves a working armor picker without relying on a successful bulk download.

**Art credit:** Renders originate with [the Helldivers Wiki](https://helldivers.wiki.gg/wiki/Armor), with WebP files and structured matching references supplied by [Helldivers 2 Data API](https://helldivers-api.dionatha.com.br/). HD2Lab is an unofficial fan project; HELLDIVERS 2 game artwork and marks belong to Arrowhead Game Studios and its licensors.

## Build a complete loadout

Choose every part of your kit:

- **Body armor and its passive** — including armor-weight and passive filtering.
- **Primary and secondary weapons** — pick tools for your preferred fighting style.
- **Throwable** — bring damage, crowd control, or utility.
- **Booster** — round out the build's squad-wide advantages.
- **Four stratagems** — combine weapons, air and orbital support, emplacements, backpacks, and vehicles.

Then tailor the scenario to **Terminids, Automatons, Illuminate, or all fronts**, along with mission type, difficulty, and solo or squad play.

## Find out how well it works together

Select **Evaluate Synergy** to get a tactical readout of the entire loadout, not just its individual items.

The report includes an overall **0–100 planning score**, plus six coverage measures:

| Coverage | What it looks at |
| --- | --- |
| Anti-heavy | Answers to heavily armored enemies |
| Swarm control | Tools for large groups and sustained pressure |
| Medium targets | Options for tougher, common threats |
| Objectives | Ability to destroy or clear mission-critical targets |
| Survivability | Protection, defensive utility, and staying power |
| Sustain | Ammunition, resupply, and long-fight effectiveness |

The app also highlights **useful interactions, gaps, redundancies, and potential conflicts**, with explanations to help you decide what to change. You remain in control of every selection.

## Let the armory decide: Randomizer

Want to test an unfamiliar setup or give your squad something to laugh about? The **Controlled Chaos Randomizer** fills the same nine loadout slots as the manual builder and feeds directly into the same synergy analysis.

There are three ways to roll:

- **Complete Chaos** — wild, unoptimized combinations drawn from the allowed equipment pool.
- **Tactical Blend** — tends toward more balanced, complementary loadouts.
- **Mission-Tuned** — favors equipment suited to your selected front and mission.

Customize the roll with rules for armor weight and passive, equipment categories, support weapons, backpacks, and required coverage. **Lock individual slots** to keep favorite gear while rerolling everything else. You can also choose whether each roll is evaluated automatically.

Chaos mode can deliberately create experimental support-weapon and backpack combinations. The app labels these as potentially non-deployable instead of treating them as ordinary legal builds. **Every stratagem must still be unique**, and a loadout may contain **at most one mech, one FRV, and one tank**—although one of each is allowed.

## Export a loadout dossier

Use **Export PDF** to save a shareable, visually styled loadout report featuring the **101st skull emblem** and tactical briefing design. Reports can include your chosen equipment, mission settings, synergy score, coverage graphics, and analysis findings. Incomplete builds can be exported as drafts.

You can also **copy a text report** to share a build quickly.

## Customize the terminal

Choose a visual aesthetic from the selector near the bottom of the page. The five built-in palettes are **Terminid (yellow)**, **Automaton (red)**, **Illuminate (purple)**, **Super Earth (blue)**, and **Chaos Divers (grey)**.

Changing the aesthetic updates the tactical interface accents without changing the current enemy front or loadout. The selection is remembered in your browser.

## December 2026 inventory audit

**Helldrivers Essential Warbond** (December 8, 2026): LAS-22 Shear (primary), BE-3 Hive (throwable), KDM-763 Pacesetter and KDM-73 Dragoon (body armor with Kinetic Displacement Mitigation), plus the three squad-wide FRV Support boosters (Gunner, Incinerator, Supply).

**Desert Legionnaires Legendary Warbond** (December 15, 2026): CE-96 Lasgun (primary), CQC-63 Crysknife (secondary), PS-26 Death Commando and PS-01 Interplanetary Soldier (Personal Shield armor), BOM-30 Stone Burner (deployable atomic device), and DI-2 Shield Piercer (support weapon).

The CE-96 Lasgun can trigger an explosive reaction when striking an active Personal Shield; HD2Lab flags this interaction in its synergy report. Vehicle-support boosters do not consume one of the four normal stratagem slots. BOM-30 is grouped under *Emplacements* in the planner because it is a manually armed placed device, not a carried support weapon.

**Artwork availability:** The verified December cache contains **10 of the 13** newly introduced gear renders (including all four armors). As of December 15, the source has not published individual artwork for the **CE-96 Lasgun**, **CQC-63 Crysknife**, and **DI-2 Shield Piercer**, so those use fallback symbols. The cache script uses the community [Helldivers 2 Data API](https://helldivers-api.dionatha.com.br/) and the original [Helldivers Wiki](https://helldivers.wiki.gg/). Newly released art can lag its in-game availability. The picker and PDFs never depend on a broken image; when official-style item art is unavailable, they use a generic fallback. Run the **Cache December 2026 equipment artwork** workflow to refresh artwork as source images appear.

**Primary sources:** [Helldrivers — PlayStation.Blog](https://blog.playstation.com/2026/12/01/helldivers-2-announces-new-essential-warbond-helldrivers-out-dec-8/) and [Wings of Annihilation / Desert Legionnaires — PlayStation.Blog](https://blog.playstation.com/2026/12/08/invasion-of-the-automatons-in-helldivers-2s-wings-of-annihilation-major-update-out-now/).

## Equipment catalog

The catalog contains **348 selectable entries**, audited December 15, 2026. This includes the full November inventory plus **all 13 standard loadout items** from **Helldrivers (December 8)** and **Desert Legionnaires (December 15)**, excluding cosmetic-only rewards and mission-specific call-ins.

| Category | Entries |
| --- | ---: |
| Body armor | 117 |
| Primary weapons | 59 |
| Secondary weapons | 27 |
| Throwables | 25 |
| Boosters | 23 |
| Stratagems | 97 |
| **Total** | **348** |

**November 2026 audit:** The late-October Liberty Day AR-23L and the October 20 Superstore SS-500 were missing; both are now in the builder. The November 3 M-104 Incinerator FRV already had a catalog entry. The Liberty Day Eagle Fly By and Orbital Confetti were temporary celebration call-ins, so they are deliberately excluded from permanent selectable stratagem slots. Weapon scoring values remain curated heuristics, not live weapon damage simulation.

The catalog is intended for normal loadout slots, so cosmetic helmets, capes, and mission-only call-ins are outside its scope. Item availability, effects, and balance can change with game updates; **the catalog is not live-synchronized**.

## What HD2Lab is—and isn't

HD2Lab is a **planning and experimentation tool**, not an in-game damage simulator or an official ranking of the strongest builds. Synergy scores use curated traits and heuristic estimates, not verified real-time damage numbers or win rates. The best loadout still depends on player skill, squad composition, objectives, and current game balance.

HD2Lab is a fan-made project and is **not affiliated with or endorsed by Arrowhead Game Studios, Sony Interactive Entertainment, or the Helldivers franchise**.

**For managed democracy. For the squad. For questionable loadout decisions.**
