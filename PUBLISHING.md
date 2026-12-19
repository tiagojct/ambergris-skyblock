# Publishing Ambergris: High and Dry on Modrinth

Status: release candidate ready. Public repository, release v0.1.1 and pack page are live; uploading to Modrinth and filling its permissions page are manual steps on the website.

## Live links

- Repository (public, MIT): https://github.com/tiagojct/ambergris-skyblock
- Release v0.1.1: https://github.com/tiagojct/ambergris-skyblock/releases/tag/v0.1.1
- Pack page: https://inabdito.eu/games/ambergris-skyblock/

## Files

- `dist/ambergris-skyblock-0.1.1.mrpack`: upload this file as version 0.1.1.
  - SHA-256 `ba70007ddc88aa8ef9d379e8152bd743e9f68bce6bd343ef8848d36a443d380b`
  - SHA-1 `1694ff1877536622c6407b1f4b1b420c8d495152`
  - 7,822,302 bytes.
  - 71 files linked to Modrinth CDN, plus `overrides/` with 55 files: 4 bundled Direwolf20 mods, VeinMiner settings/groups/patterns (Ores and Logs only), Sodium Dynamic Lights config, key-binding `options.txt`, the High and Dry datapack (30 recipe files plus `pack.mcmeta`, 31 files) and the Patchouli guide book (15 files: `book.json`, 4 categories, 10 entries).
  - 75 mods in total (71 Modrinth jars + 4 bundled jars). All jars match the tested instance by SHA-1.
- `pack-icon.png`: 512 x 512 square icon (floating dirt island with an oak tree and lit workshop window under a crescent moon, above the far sea) drawn from `design/make_assets.py`.
- `pack-banner.png`: 1280 x 720 gallery banner (meta line reads 75 MODS). Upload it as the first Modrinth gallery image. Alt text: `Ambergris: High and Dry banner: a pixel-art floating island with an oak tree and a lit workshop above an amber whale in a dark teal night sky, with the words "The sea is down there. The machines are up here."`
- `README.md`: description text for the Modrinth page (it also works as the repository README).
- `MODS.md`: complete credits table with versions, authors, licenses and links (71 Modrinth mods + 4 bundled).
- `DESIGN.md` and `design/make_assets.py`: palette, type, copy rules and source for the icon and banner. Font license: `design/fonts/OFL.txt`.
- `overrides/`: source of the override files packed into the mrpack. All are already inside `dist/ambergris-skyblock-0.1.1.mrpack`; no rebuild is needed for a design pass.

## Project fields

- Project type: Modpack
- Name: Ambergris: High and Dry
- Slug: `ambergris-skyblock` (free on Modrinth on 2026-12-19)
- Summary: `The skyblock sibling of Ambergris: 75 mods for Minecraft 1.21.1 NeoForge, Ex Deorum on one block of dirt, Mekanism and AE2 to follow, tested on 8 GB.`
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

## Version 0.1.1 changelog

```
Leaves stay until you break them.

- Removes Leaves Be Gone from the pack. It decayed disconnected leaves in 5-20 ticks, which deleted the starting oak tree before its saplings could be harvested. Leaves now stay until you break them, so saplings and silkworms are not lost.
- Pack contents change: 75 mods (71 from Modrinth plus the four bundled Direwolf20 mods). Puzzles Lib stays because Easy Anvils needs it.
- Guide book and website updated with the leaf change.
- Everything else from 0.1.0: Ex Deorum Void World, the High and Dry datapack, boosted sifting, custom AE2 recipes, the Patchouli guide, VeinMiner Ores and Logs only, compasses removed, Sodium Dynamic Lights in SLOW mode.
```

## External content permissions

The mrpack stores these files in `overrides/mods/`, so Modrinth withholds version 0.1.1 until the permissions page is filled. For each file choose "License" and enter the source URL; all four are MIT:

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
3. Create version `0.1.1`, upload `dist/ambergris-skyblock-0.1.1.mrpack`, paste the changelog and submit it.
4. Open the project Permissions page. Resolve the four bundled files with the table above.
5. Submit the project for review. Once approved, the version becomes public.

## Rebuild

Run `python3 -I build-mrpack.py 0.1.2` (or another version) to rebuild. `build-mrpack.py` pins Polymorph 1.2.0+1.21.1 and MezzConfig 0.7.3, resolves required dependencies from Modrinth, and packs everything in `overrides/` into the mrpack: options, configs, bundled jars, `global_packs/required_data/high_and_dry/` and `patchouli_books/high_and_dry_guide/`.

## Tested

- Tested instance in Prism Launcher: Minecraft 1.21.1, NeoForge 21.1.268, Java 21, 4 GB heap, 75 jars on an M1 MacBook Pro with 8 GB. Title screen loads with zero mod errors.
- New world with the default preset: Ex Deorum Void World; one dirt block at y=64 with an oak tree; player spawns on the canopy with a torch and full wooden watering can.
- Leaf regression test: Leaves Be Gone is not in the 75 mod jars. A test oak log and two leaf blocks were placed; the log was removed; both leaf blocks were still present after 15 seconds, well past the old 5-20 tick decay window.
- Global Packs loads `high_and_dry` automatically; 7502 recipes load with no recipe errors; key custom recipe ids accepted by `/recipe give`.
- Patchouli opens the High and Dry guide (landing page, category, entries and crafting pages rendered); VeinMiner reports 2 groups.
- Pack page live at https://inabdito.eu/games/ambergris-skyblock/.
- Not tested end to end: a full playthrough to Mekanism fission and AE2 autocrafting; automated sieve or compactor runs in a machine.

## Known issue

Prism Launcher's join-world-on-launch option (also `--world`) crashes Inventory Profiles Next 2.2.5 on this pack during the loading screen. Launch to the title screen and select the world in game. Quick play on the Modrinth App has not been tested.
