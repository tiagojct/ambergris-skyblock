# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Parents, mostly dads, who play Minecraft singleplayer in the evening after the children are asleep. They have a short window (often 30 to 60 minutes), may be tired, and play on a modest machine (the reference setup is an Apple M1 MacBook Pro with 8 GB of memory). They want to build and automate, feel a small sense of progress, and stop without chores. Some of them have already played Ambergris and want a fresh map with the same bench.

## Product Purpose

Ambergris: High and Dry is a skyblock variant of Ambergris for Minecraft 1.21.1 on NeoForge. 75 mods: Ex Deorum and Ex Machinis start you on a small floating island, then Mekanism, Applied Energistics 2, Powah, storage, maps and the same small quality-of-life tools take over. A session should fit into a quiet hour: sift, build, automate one more thing, save and quit. Success is an install that runs well on 8 GB, a first hour that does not stall in the void, and a guide book that answers the next question without a wiki tab.

## Positioning

A small, considerate skyblock tech pack for the after-bedtime hour. It has 75 mods instead of 300, keeps Ambergris's tuned key bindings and sensible defaults, works on an 8 GB M1 Mac, and removes the grind that skyblocks often add (boosted sifting for Mekanism and AE2 resources, craftable AE2 presses and sky stone, string leather, and a short Patchouli field guide). No shaders, no 300-mod homework, no questbook grind.

## Operating Context

Installed from Modrinth or Prism Launcher; Minecraft 1.21.1 with NeoForge 21.1.268; Java 21; 4 GB allocated. Played with keyboard and mouse in singleplayer or LAN. The Modrinth project page is where the pack is discovered, judged and installed. The repository README mirrors the page. The pack file is `dist/ambergris-skyblock-0.1.1.mrpack`. Creating a new world with the default preset makes an Ex Deorum Void World; the first join gives a torch and a full wooden watering can.

## Capabilities and Constraints

- 75 mods; 71 from Modrinth plus four MIT-licensed Direwolf20 mods bundled in overrides.
- Runs on an Apple M1 with 8 GB of memory; no shaders; Sodium Dynamic Lights set to SLOW.
- VeinMiner (Left Alt, Left Option on a Mac) covers ores and logs, 64 blocks per use. The Stone group is removed so stone platforms survive.
- Leaves Be Gone is removed so leaves stay until broken; saplings and silkworms are not lost to fast decay.
- Ex Deorum, Ex Machinis, Patchouli and Global Packs added; Nature's Compass and Explorer's Compass removed.
- High and Dry datapack adds boosted sifting and custom recipes; Patchouli guide book lives in `overrides/patchouli_books/high_and_dry_guide/`.
- Singleplayer and LAN; dedicated servers are not tested.
- Known issue: Prism Launcher join-world-on-launch crashes Inventory Profiles Next 2.2.5.
- Name: Ambergris: High and Dry. Pack file version is 0.1.1.

## Brand Commitments

- Name: Ambergris: High and Dry (sibling of Ambergris; the original pack is unchanged).
- Voice: warm and lightly funny, like a friend showing you a neat setup after the kids are asleep; relaxed, specific, never noisy or bro-ish. No emojis.
- Direction: sibling of the Ambergris identity (see `DESIGN.md`). Night sea palette, amber whale, now a floating island with an oak tree and lit window, with the tagline "The sea is down there. The machines are up here."
- Icon and banner: floating island and sky whale (`pack-icon.png`, `pack-banner.png`), authored in `design/make_assets.py`.
- License: MIT for the pack's configuration, datapack, guide, documentation and artwork.

## Evidence on Hand

- Tested instance: Apple M1 MacBook Pro, 8 GB, 75 jars, 4 GB heap; title screen with zero mod errors; new default world is an Ex Deorum Void World with one dirt block at y=64 and one oak tree; the player spawns on the tree canopy with a torch and a full wooden watering can. Leaf regression test passed: leaves survived 15 seconds after the log was removed.
- Global Packs loaded the `high_and_dry` datapack automatically; 7502 recipes loaded with no recipe errors; the key custom recipe ids (guide book, sky stone block, blaze rod, presses, compactor, boosted sift) were checked with `/recipe give`.
- Patchouli opened the High and Dry guide book from `patchouli_books/high_and_dry_guide/` with categories, entries and crafting pages rendering; VeinMiner server config reported two groups (Ores and Logs).
- Pack contents, versions, licenses and links are in `MODS.md`; release instructions are in `PUBLISHING.md`; build is `build-mrpack.py`.
- No testimonials, download counts, user quotes or benchmarks exist; do not invent them.
- End-to-end playthrough to Mekanism fission and AE2 autocrafting has not been played; recipes were checked against mod jars and the in-game recipe manager.

## Product Principles

1. Short sessions count. Every convenience should save minutes, not add setup.
2. Small is the feature. 75 mods, 8 GB, a readable control list.
3. Competence without homework. The pack should make the player feel smart, not study for it.
4. Funny, not loud. The joke is gentle and the tone stays adult.
5. Honest specifics. Real numbers, real tested facts, no hype.
