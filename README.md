# Ambergris: High and Dry

The sea is down there. The machines are up here.

Ambergris: High and Dry is the skyblock sibling of Ambergris for Minecraft 1.21.1 on NeoForge. You spawn on the canopy of one oak tree growing on a single block of dirt, and the game hands you a torch and a full wooden watering can. Ex Deorum supplies the sieve, the crook, the barrel and the crucible. Mekanism, Applied Energistics 2, Powah and the rest of the Ambergris bench are still here, waiting for the ore chunks you sift out of gravel. 75 mods, no shaders, no 300-mod reading list, and one small Patchouli field guide you can craft from paper and a stick.

It is built and tested on an Apple M1 MacBook Pro with 8 GB of memory and a 4 GB game heap. The original Ambergris pack is separate and unchanged.

Pack page: https://inabdito.eu/games/ambergris-skyblock/ · Source and releases: https://github.com/tiagojct/ambergris-skyblock

## What a floating hour looks like

Punch the oak tree you spawn on. Turn it into planks and sticks, craft a crook, a wooden hammer, an oak sieve, a barrel and a crucible. Water leaves in the crucible for water; compost leaves and saplings in the barrel for dirt. Sieve dirt for stone pebbles, make cobblestone, hammer it to gravel, sand and dust. Sift gravel for osmium and uranium chunks. Put the chunks and a bucket of lava into Mekanism and let the machines take the evening from there.

When you want a hint, open High and Dry, the included guide book. It has the first hour, the sifts, the recipes this pack adds and the short list of what changed.

## Why this pack

- 75 mods, not 300. Enough tech to fill an evening, small enough to understand without a wiki tab open. A wiki tab is allowed, though.
- Kind to a modest machine. The same base as Ambergris: tested on an M1 MacBook Pro with 8 GB and a 4 GB heap. No shaders, and Sodium Dynamic Lights runs in slow mode.
- Skyblock without the busywork. The void world preset is the default. VeinMiner keeps Ores and Logs and drops the Stone group, so holding it on a stone platform will not take the floor with it. Left Alt (Left Option on a Mac) is the vein-mine key.
- Ores without a mine. Ex Deorum sifting covers iron, copper, gold, coal and the rest. High and Dry adds boosted chances for osmium, uranium, fluorite, certus quartz and sky dust, custom recipes for the AE2 sky stone blocks and inscriber presses, and a few other shortcuts so progression does not stall in the void.
- A small guide in game. Patchouli adds a field guide written for this pack, with the resource chains and the custom recipes. Craft it from paper and a stick, or find it in the Tools and Utilities creative tab.
- No compasses. Nature's Compass and Explorer's Compass were dropped from the skyblock pack; there is nothing to find in a void anyway.

## Install

- Modrinth App: search for Ambergris: High and Dry and install version 0.1.1 once the listing is live.
- Prism Launcher 12: Add Instance > Import, then select `ambergris-skyblock-0.1.1.mrpack` from the Releases page or `dist/`.
- Minecraft 1.21.1, NeoForge 21.1.268, Java 21. Allocate 4 GB. Singleplayer or LAN.
- Make a new world and accept the default world type: it is Ex Deorum's Void World. You arrive on the canopy of the starting oak tree with a torch and a full wooden watering can.
- Known issue: do not use Prism Launcher's join-world-on-launch option (or `--world`) with this pack. Inventory Profiles Next 2.2.5 crashes on that quick-play path. Launch to the title screen and pick the world there.

## Controls

The pack ships these bindings. Change them in Options > Controls if you like; the defaults are chosen so the important ones do not clash.

| Key | Action | Mod |
|---|---|---|
| Left Alt (Left Option on a Mac), hold | Vein mine logs and ores; scroll to change pattern, Shift + scroll to change width and depth | VeinMiner |
| Right Alt (Right Option on a Mac) | Pattern config screen | VeinMiner Hotkey |
| B | Open backpack | Sophisticated Backpacks |
| C | Move items between backpack and the container you look at | Sophisticated Backpacks |
| Option + Z / Option + X | Toggle backpack upgrades 1 and 2 on a Mac; on other systems use Alt + Z / Alt + X | Sophisticated Backpacks |
| Middle mouse button | Sort a Sophisticated storage menu | Sophisticated Core |
| M | World map | Xaero's World Map |
| O | New waypoint | Xaero's Minimap |
| U | Waypoint list | Xaero's Minimap |
| Y | Minimap settings | Xaero's Minimap |
| Z | Enlarge minimap | Xaero's Minimap |
| G, hold over an item | Open the AE2 guide | AE2 (GuideME) |
| V | Switch tool ability | Just Dire Things |
| N | Change mode of the held Mekanism item | Mekanism |
| Shift + N | Item description | Mekanism |
| Shift + V / G / J / B | Helmet, chest, legs, boots mode | Mekanism |
| Shift + H | Show or hide the HUD | Mekanism |
| Option + G | Gadget settings | Building Gadgets 2 |
| Option + U | Undo | Building Gadgets 2 |
| Option + H | Anchor | Building Gadgets 2 |
| Option + R | Range | Building Gadgets 2 |
| T, in inventory | Show or hide the trash slot | TrashSlot |
| K, in crafting grid | Compress items | Crafting Tweaks |
| C or I, over a module in the router menu | Configure module, module info | Modular Routers |

In menus, JEI uses R (recipe), U (uses), A (bookmark) and Ctrl + F (search). These keys work only in menus. On a Mac, the Option key is the Alt key shown in the config files.

## What High and Dry changes

- World: the Ex Deorum Void World is the default preset for new worlds. The Nether and the End are void too.
- Start: one dirt block with an oak tree and the canopy you spawn on. Ex Deorum gives a torch and a full wooden watering can on first join.
- Sifting boosts, applied to both normal and compressed sieves:
  - Gravel, flint mesh: extra 8 percent osmium ore chunk; iron mesh: extra 10 percent osmium ore chunk.
  - Gravel, flint mesh: 6 percent uranium ore chunk; iron mesh: 9 percent uranium ore chunk.
  - Dust, flint mesh: 12 percent fluorite gem; iron mesh: 18 percent fluorite gem.
  - Dust, iron mesh: extra 10 percent sky dust.
  - Sand, flint mesh: extra 5 percent charged certus quartz crystal; iron mesh: extra 8 percent charged certus quartz crystal.
  - Sand, iron mesh: extra 10 percent certus quartz crystal.
- New recipes:
  - High and Dry guide book: paper and a stick.
  - Leather: four string.
  - Blaze rod: two blaze powder.
  - Sky stone block: four stone around one sky dust. Smelt it for smooth sky stone.
  - Inscriber presses: one iron block plus certus quartz crystal (silicon), gold ingot (logic), redstone (calculation) or diamond (engineering).
  - Flux Compactor: four osmium ore chunks into one osmium ore, and four uranium ore chunks into one uranium ore (the usual Ex Deorum two by two crafting recipes still work too).
- VeinMiner has two groups: Ores and Logs. The Stone group is removed.
- Leaves Be Gone is left out of High and Dry. Leaves stay until you break them, so a fast tree harvest does not cost you the saplings and silkworms you need.

## A few settings worth knowing

- VeinMiner works on Ores (`#c:ores`, pickaxes) and Logs (`#minecraft:logs`, axes). A use breaks up to 64 blocks, has no cooldown, breaks them at once and uses durability for each block. It requires the correct tool and has no hunger cost. Anonymous metrics are off.
- Sodium Dynamic Lights uses mode SLOW. Set it to OFF in its config if you want more frames.
- Render distance 10 and simulation distance 10 in the tested setup. Lower either on slower machines.
- The key bindings, these settings, the VeinMiner pattern list, the High and Dry datapack and the Patchouli guide live in `overrides/` in the pack.
- Singleplayer and LAN are tested. Dedicated servers are not.

## What is inside

Performance: Sodium, Sodium Extra, Reese's Sodium Options, Lithium, FerriteCore, ModernFix, ImmediatelyFast, Entity Culling, More Culling, Dynamic FPS.

Tech: Mekanism, Mekanism Generators, Mekanism Tools, Mekanism Additions, Applied Energistics 2, Applied Energistics 2 Wireless Terminals, Applied Mekanistics, Powah, Modular Routers, LaserIO, Just Dire Things, Mining Gadgets, Building Gadgets 2.

Skyblock: Ex Deorum, Ex Machinis: Divitiae Deorum, Patchouli, Global Packs.

Storage, inventory and interface: Sophisticated Storage, Sophisticated Backpacks, Sophisticated Core, Inventory Profiles Next, libIPN, Mouse Tweaks, Crafting Tweaks, TrashSlot, JEI, Jade, Jade Addons, Polymorph, AppleSkin, Controlling, Searchables, Just Enough Resources, Enchantment Descriptions, Shulker Box Tooltip.

Maps and travel: Xaero's Minimap, Xaero's World Map, Waystones, NetherPortalFix.

Building, mining and farming: VeinMiner, VeinMiner Hotkey, Right Click Harvest, Clumps, Easy Anvils, Easy Magic, Torchmaster, Carry On, Comforts.

Cosmetic: Model Gap Fix, 3D Skin Layers, BetterF3, Sodium Dynamic Lights.

Libraries: Architectury API, Balm, Bookshelf, Cloth Config, GuideME, JamLib, Kotlin for Forge, KotlinLangForge, MezzConfig, Puzzles Lib, Prickle, TxniLib, Sodium Options API.

The full list with versions, authors, licenses and links is in `MODS.md`.

## Credits and license

The mods remain under their own licenses. The full list with versions, authors, licenses and links is in `MODS.md`.

Four Direwolf20 mods are bundled in `overrides/mods/` because they are not published on Modrinth. They are unmodified author builds under the MIT license:

| Mod | Version | Authors | Source |
|---|---|---|---|
| Building Gadgets 2 | 21.1.1 | Direwolf20 | https://github.com/Direwolf20-MC/BuildingGadgets2 |
| Just Dire Things | 1.5.7 | Direwolf20 | https://github.com/Direwolf20-MC/JustDireThings |
| LaserIO | 1.9.11 | Direwolf20, ErrorMikey | https://github.com/Direwolf20-MC/LaserIO |
| Mining Gadgets | 1.18.8 | Direwolf20, ErrorMikey | https://github.com/Direwolf20-MC/MiningGadgets |

Icon and banner were drawn for this pack with `design/make_assets.py`, based on the Ambergris identity. The typeface is Bricolage Grotesque (SIL OFL 1.1; license in `design/fonts/OFL.txt`). Palette: night petrol, lamp amber, cream, with island greens and earth tones.

Pack configuration, documentation, datapack, guide book and artwork are released under the MIT License. See `LICENSE`.
