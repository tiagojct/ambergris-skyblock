# Publishing Ambergris: High and Dry on Modrinth

Status: release candidate ready. Public repository, release v0.1.0 and pack page are live; uploading to Modrinth and filling its permissions page are manual steps on the website.

## Live links

- Repository (public, MIT): https://github.com/tiagojct/ambergris-skyblock
- Release v0.1.0: https://github.com/tiagojct/ambergris-skyblock/releases/tag/v0.1.0
- Pack page: https://inabdito.eu/games/ambergris-skyblock/

## Files

- `dist/ambergris-skyblock-0.1.0.mrpack`: upload this file as version 0.1.0.
  - SHA-256 `4763913dac0eb92e3e87ab5b721e02f12eb8f45feab9666956621631a930a450`
  - SHA-1 `456724e7278affd9c9d43cfc361fbe3e37ff1497`
  - 7,822,407 bytes.
  - 72 files linked to Modrinth CDN, plus `overrides/` with 55 files: 4 bundled Direwolf20 mods, VeinMiner settings/groups/patterns (Ores and Logs only), Sodium Dynamic Lights config, key-binding `options.txt`, the High and Dry datapack (30 recipe files plus `pack.mcmeta`, 31 files) and the Patchouli guide book (15 files: `book.json`, 4 categories, 10 entries).
  - 76 mods in total (72 Modrinth jars + 4 bundled jars). All jars match the tested instance by SHA-1.
- `pack-icon.png`: 512 x 512 square icon (floating dirt island with an oak tree and lit workshop window under a crescent moon, above the far sea) drawn from `design/make_assets.py`.
- `pack-banner.png`: 1280 x 720 gallery banner. Upload it as the first Modrinth gallery image. Alt text: `Ambergris: High and Dry banner: a pixel-art floating island with an oak tree and a lit workshop above an amber whale in a dark teal night sky, with the words "The sea is down there. The machines are up here."`
- `README.md`: description text for the Modrinth page (it also works as the repository README).
- `MODS.md`: complete credits table with versions, authors, licenses and links (72 Modrinth mods + 4 bundled).
- `DESIGN.md` and `design/make_assets.py`: palette, type, copy rules and source for the icon and banner. Font license: `design/fonts/OFL.txt`.
- `overrides/`: source of the override files packed into the mrpack. All are already inside `dist/ambergris-skyblock-0.1.0.mrpack`; no rebuild is needed for a design pass.

## Project fields

- Project type: Modpack
- Name: Ambergris: High and Dry
- Slug: `ambergris-skyblock` (free on Modrinth on 2026-12-19)
- Summary: `The skyblock sibling of Ambergris: 76 mods for Minecraft 1.21.1 NeoForge, Ex Deorum on one block of dirt, Mekanism and AE2 to follow, tested on 8 GB.`
- Categories: technology, lightweight, optimization (optional)
- Environment: client required; dedicated server not supported/tested
- Description: contents of `README.md`
- Icon: `pack-icon.png`
- Gallery: `pack-banner.png` first, with the alt text above
- License: MIT (`LICENSE`). The mods keep their own licenses; the pack's own configurations, documentation, datapack, guide book and artwork are MIT.
- Links for the Modrinth project Links panel:
  - Issue tracker: https://github.com/tiagojct/ambergris-skyblock/issues
  - Source code: https://github.com/tiagojct/ambergris-skyblock
  - Wiki page: https://inabdito.eu/games/ambergris-skyblock/
  - Discord invite: leave empty (there is no Discord)
- Homepage: https://inabdito.eu/games/ambergris-skyblock/

## Version 0.1.0 changelog

```
First public version.

- 76 mods for Minecraft 1.21.1 on NeoForge 21.1.268: Ex Deorum and Ex Machinis skyblock start, Mekanism, Applied Energistics 2, Powah, storage and map tools, performance mods and small quality-of-life additions.
- Ex Deorum Void World is the default world preset; one dirt block with an oak tree and a starting torch and wooden watering can. Nether and End are void too.
- High and Dry datapack: boosted sifting for osmium, uranium, fluorite, certus quartz and sky dust; recipes for the AE2 sky stone block, four inscriber presses, leather from string, blaze rods from blaze powder, the guide book and Ex Machinis compactor recipes for osmium and uranium ore chunks.
- Patchouli guide book (15 files) in overrides/patchouli_books/high_and_dry_guide.
- VeinMiner has Ores and Logs only; the Stone group is removed. Nature's Compass and Explorer's Compass removed.
- Sodium Dynamic Lights runs in SLOW mode for better frame rates on 8 GB machines.
```

## External content permissions

The mrpack stores these files in `overrides/mods/`, so Modrinth withholds version 0.1.0 until the permissions page is filled. For each file choose "License" and enter the source URL; all four are MIT:

| File | Project | License | Source |
|---|---|---|---|
| `buildinggadgets2-21.1.1.jar` | Building Gadgets 2 21.1.1 | MIT | https://github.com/Direwolf20-MC/BuildingGadgets2 |
| `justdirethings-1.5.7.jar` | Just Dire Things 1.5.7 | MIT | https://github.com/Direwolf20-MC/JustDireThings |
| `laserio-1.9.11.jar` | LaserIO 1.9.11 | MIT | https://github.com/Direwolf20-MC/LaserIO |
| `mininggadgets-1.18.8.jar` | Mining Gadgets 1.18.8 | MIT | https://github.com/Direwolf20-MC/MiningGadgets |

Each jar contains its own license file. The mods are unmodified copies from the authors' CurseForge releases.

## Steps

1. On modrinth.com, create a project, upload `pack-icon.png`, paste `README.md` into the description, and set the fields above, including the Links panel.
2. Upload `pack-banner.png` as the first gallery image.
3. Create version `0.1.0`, upload `dist/ambergris-skyblock-0.1.0.mrpack`, paste the changelog and submit it.
4. Open the project Permissions page. Resolve the four bundled files with the table above.
5. Submit the project for review. Once approved, the version becomes public.

## Rebuild

Run `python3 -I build-mrpack.py 0.1.1` (or another version) to rebuild. `build-mrpack.py` pins Polymorph 1.2.0+1.21.1 and MezzConfig 0.7.3, resolves required dependencies from Modrinth, and packs everything in `overrides/` into the mrpack: options, configs, bundled jars, `global_packs/required_data/high_and_dry/` and `patchouli_books/high_and_dry_guide/`.

## Tested

- Tested instance in Prism Launcher: Minecraft 1.21.1, NeoForge 21.1.268, Java 21, 4 GB heap, 76 jars on an M1 MacBook Pro with 8 GB. Title screen loads with zero mod errors.
- New world with the default preset: Ex Deorum Void World; one dirt block at y=64 with an oak tree; player spawns on the canopy with a torch and full wooden watering can.
- Global Packs loads `high_and_dry` automatically; 7502 recipes load with no recipe errors; key custom recipe ids accepted by `/recipe give`.
- Patchouli opens the High and Dry guide (landing page, category, entries and crafting pages rendered); VeinMiner reports 2 groups.
- Pack page live at https://inabdito.eu/games/ambergris-skyblock/ after GitHub Actions run 50494059558 (attempt 2); HTML, CSS, JS, fonts, icon, og image and both sprites return 200. Not tested end to end: a full playthrough to Mekanism fission and AE2 autocrafting; automated sieve or compactor runs in a machine.

## Known issue

Prism Launcher's join-world-on-launch option (also `--world`) crashes Inventory Profiles Next 2.2.5 on this pack during the loading screen. Launch to the title screen and select the world in game. Quick play on the Modrinth App has not been tested.
