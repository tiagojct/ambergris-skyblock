# Ambergris: High and Dry design identity

## Idea

The same after-bedtime workshop, one storey higher. The house is dark and quiet, the desk lamp is on, and a small island floats in the night sky with one oak tree and a lit workshop window. An amber whale swims through the stars below it, above a sea that is now very far down. The tone stays the same: a friend showing you a neat setup after the kids are asleep. Warm, specific, lightly funny, never loud.

This is a sibling identity for the skyblock variant. It keeps the palette, type and whale of Ambergris, and adds a floating island with leaves, earth and a lit window.

## Direction contract

- THESIS: A small skyblock pack for the quiet hour after bedtime. The page and the pack should feel like looking up from the same desk lamp to a small island in the dark, not like a loud skyblock grind.
- OWN-WORLD: The deep petrol teal night bands, lamp amber and cream pixel light, hard square pixels on an 8 px grid and Bricolage Grotesque at heavy weight for the name. The recurring subject is the amber sperm whale in a night sky, now joined by a floating dirt island with an oak tree and a tiny lit workshop. The far sea sits along the bottom edge.
- STORY: A tired player sees "The sea is down there. The machines are up here.", understands that the pack is the same small bench with a new starting island, and installs it because it promises a good hour rather than a second job.
- FIRST VIEWPORT: On the banner, a left-hand type stack (eyebrow, two-line "High and Dry", two-line amber tagline, meta line) sits against the dark sky while the floating island, tree, lit window, whale, crescent moon and far sea fill the right half. On the Modrinth page, the icon, name, tagline and opening paragraph do the same job before any list appears.
- FORM: Authored pixel-art scene and type-led poster for the banner, square pixel emblem for the icon, and short warm sections for the page copy. No generated hero soup, no stock grass block.
- FINISH: Every raster is reproducible from `design/make_assets.py` and has been checked at full size and small thumbnail size.

## Palette

| Role | Hex | Use |
|---|---|---|
| Night | `#07131A` | top sky band, silhouettes |
| Deep petro | `#0A1B24` | sky base |
| Petro | `#0D242E` | mid sky |
| Sea | `#091D26` | sea far below |
| Sea lift | `#0F2D38` | wave dashes |
| Sea light | `#184452` | wave accents |
| Amber | `#F3A639` | whale body, moon, windows, tagline accent |
| Amber light | `#FFD37D` | whale highlight, lamp highlights |
| Amber dark | `#BF6C20` | reflections, shadow detail |
| Cream | `#F8E8C4` | wordmark, small sparks |
| Mint | `#97BEB6` | star accents, meta line |
| Grass | `#568A66` | island grass cap |
| Grass light | `#80B282` | grass highlights, canopy light |
| Grass dark | `#375F4C` | canopy shadow, grass edge |
| Dirt | `#7C5434` | island body, tree trunk |
| Dirt dark | `#563925` | island shadow, roots, outlines |
| Dirt light | `#966A42` | dirt highlights, wood |
| Stone | `#707C79` | small stones in the dirt |
| Wood | `#825630` | house walls, trunk |

## Typography

Bricolage Grotesque variable font (SIL OFL 1.1, `design/fonts/OFL.txt`).

- Wordmark and banner title: weight 800, optical size 96, width 92.
- Tagline: weight 500, 33 px on the 1280 x 720 banner.
- Eyebrow and meta: weight 500 to 600, tracked uppercase.
- Public copy: plain prose and tables, no emojis.

## Assets

- `pack-icon.png`: 512 x 512. A floating pixel-art island with an oak tree and a lit workshop window, under a crescent moon, above the dark sea. 64-cell pixel art scaled 8x for crisp pixels.
- `pack-banner.png`: 1280 x 720. Left type stack and right pixel sky: floating island with tree and lit window, amber whale swimming below it, crescent moon and far sea. Use as the first Modrinth gallery image. Alt text: `Ambergris: High and Dry banner: a pixel-art floating island with an oak tree and a lit workshop above an amber whale in a dark teal night sky, with the words "The sea is down there. The machines are up here."`
- Sources: `design/make_assets.py`. Rebuild with `uv run --with pillow python3 design/make_assets.py`.

## Copy rules

- Warm and lightly funny, like a friend talking after the kids are asleep. Adult, never bro-ish.
- Specific over superlative: 75 mods, 8 GB, M1 MacBook Pro, 4 GB heap, one dirt block, 64 blocks.
- No fake testimonials, download counts or benchmarks.
- Avoid AI tells listed in Tiago's prose rules: no "not X, it's Y", no magic adverbs, no signposted conclusions, no emoji.
