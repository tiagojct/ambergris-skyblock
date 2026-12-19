#!/usr/bin/env python3
"""Build the Ambergris: High and Dry icon and Modrinth banner from pixel art and type.

Run: uv run --with pillow python3 design/make_assets.py
Outputs: pack-icon.png (512x512), pack-banner.png (1280x720).
Fonts: Bricolage Grotesque (SIL OFL 1.1, see fonts/OFL.txt).
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FONT = ROOT / "design" / "fonts" / "BricolageGrotesque.ttf"

# Shared night palette: deep petrol teal, amber lamp light, small cream sparks.
NIGHT0 = (7, 19, 26)
NIGHT1 = (10, 27, 36)
NIGHT2 = (13, 36, 46)
SEA0 = (9, 29, 38)
SEA1 = (15, 45, 56)
SEA2 = (24, 68, 82)
AMBER = (243, 166, 57)
AMBER_LT = (255, 211, 125)
AMBER_DK = (191, 108, 32)
CREAM = (248, 232, 196)
MINT = (151, 190, 182)
STAR = (246, 211, 143)

# Island colours: the same night, with a bit of earth and leaves in it.
GRASS = (86, 138, 102)
GRASS_LT = (128, 178, 130)
GRASS_DK = (55, 95, 76)
DIRT = (124, 84, 52)
DIRT_DK = (86, 57, 37)
DIRT_LT = (150, 106, 66)
STONE = (112, 124, 121)
WOOD = (130, 86, 48)


def font(size, weight=700, opsz=96, width=100):
    f = ImageFont.truetype(str(FONT), size)
    f.set_variation_by_axes([opsz, weight, width])
    return f


def draw_poly(px, g, points, color):
    layer = Image.new("L", (g, g), 0)
    ImageDraw.Draw(layer).polygon(points, fill=255)
    lp = layer.load()
    for y in range(g):
        for x in range(g):
            if lp[x, y]:
                px[x, y] = color + (255,) if len(px[x, y]) == 4 else color


def draw_rect(px, g, x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(g - 1, y1) + 1):
        for x in range(max(0, x0), min(g - 1, x1) + 1):
            if len(px[x, y]) == 4:
                px[x, y] = color + (255,)
            else:
                px[x, y] = color


def draw_layer_rect(px, g, x0, y0, x1, y1, color):
    for y in range(max(0, y0), min(g - 1, y1) + 1):
        for x in range(max(0, x0), min(g - 1, x1) + 1):
            px[x, y] = color + (255,)


def whale_layer():
    """64x64 RGBA layer: an amber sperm whale with a spout of star spray."""
    g = 64
    layer = Image.new("RGBA", (g, g), (0, 0, 0, 0))
    px = layer.load()

    body = [(10, 22), (15, 19), (21, 17), (29, 17), (36, 18), (42, 20),
            (47, 23), (50, 26), (50, 30), (46, 33), (40, 35), (32, 36),
            (23, 37), (17, 36), (13, 34), (10, 32), (9, 28), (9, 25)]
    tail = [(48, 26), (53, 26), (56, 21), (59, 16), (61, 15), (60, 22),
            (58, 28), (60, 34), (61, 37), (58, 36), (54, 33), (50, 32), (46, 31)]
    belly = [(13, 33), (18, 34), (24, 35), (32, 34), (40, 33), (46, 31),
             (49, 31), (47, 33), (40, 35), (32, 36), (23, 37), (17, 36), (13, 34)]
    top_hi = [(10, 22), (15, 19), (21, 17), (29, 17), (36, 18), (42, 20),
              (45, 22), (40, 22), (33, 20), (26, 19), (20, 20), (15, 22), (11, 25)]
    tail_hi = [(56, 21), (59, 16), (61, 15), (60, 22), (58, 28), (57, 26)]

    draw_poly(px, g, body, AMBER)
    draw_poly(px, g, tail, AMBER)
    draw_poly(px, g, belly, AMBER_LT)
    draw_poly(px, g, top_hi, AMBER_LT)
    draw_poly(px, g, tail_hi, AMBER_LT)

    for x, y in [(59, 33), (60, 35), (61, 36), (58, 35), (57, 34), (60, 34)]:
        px[x, y] = AMBER_DK + (255,)

    draw_rect(px, g, 18, 23, 19, 24, NIGHT0)
    px[18, 23] = CREAM + (255,)
    for x in range(11, 16):
        px[x, 31] = AMBER_DK + (255,)

    for x, y, c in [(24, 15, CREAM), (23, 13, AMBER_LT), (25, 11, CREAM),
                    (21, 11, STAR), (27, 8, CREAM), (22, 8, AMBER),
                    (29, 13, AMBER_LT), (27, 15, CREAM), (20, 15, AMBER_LT)]:
        px[x, y] = c + (255,)
    return layer


def island_layer():
    """48x40 RGBA layer: a floating dirt island with an oak tree and a lit house."""
    w, h = 48, 40
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    px = layer.load()

    # Tree canopy, drawn as a lumpy pixel cloud.
    canopy = [
        (0, 17, 21), (1, 15, 24), (2, 13, 26), (3, 12, 27), (4, 10, 29),
        (5, 9, 30), (6, 8, 31), (7, 9, 30), (8, 10, 29), (9, 11, 27),
        (10, 12, 25), (11, 14, 23), (12, 16, 21), (13, 17, 20),
    ]
    for y, x0, x1 in canopy:
        draw_layer_rect(px, h, x0, y, x1, y, GRASS_DK)
    # Light on the upper left, darker hollows on the right.
    for y, x0, x1 in [(2, 15, 21), (3, 13, 19), (4, 12, 18), (5, 11, 17),
                      (6, 10, 15), (7, 11, 14), (8, 12, 15), (9, 13, 16)]:
        draw_layer_rect(px, h, x0, y, x1, y, GRASS)
    for x, y in [(14, 4), (15, 5), (16, 5), (13, 6), (14, 7), (17, 6),
                 (15, 8), (12, 8), (18, 4), (19, 3), (16, 10), (18, 9),
                 (11, 7), (20, 6), (21, 7)]:
        px[x, y] = GRASS_LT + (255,)
    for x, y in [(22, 5), (24, 6), (25, 7), (23, 8), (27, 8), (26, 9),
                 (21, 10), (19, 11), (23, 10), (29, 7)]:
        px[x, y] = GRASS_DK + (255,)
    for x, y in [(9, 7), (10, 5), (15, 1), (17, 2), (12, 9), (8, 8)]:
        px[x, y] = NIGHT2 + (255,)

    # Trunk and roots.
    draw_layer_rect(px, h, 20, 11, 21, 19, WOOD)
    draw_layer_rect(px, h, 20, 11, 20, 18, DIRT_LT)
    for x, y in [(19, 18), (22, 18), (18, 19), (23, 19), (20, 12), (21, 14)]:
        px[x, y] = DIRT_DK + (255,)

    # Tiny workshop on the right shoulder of the island.
    draw_layer_rect(px, h, 30, 12, 38, 18, DIRT_DK)        # walls
    draw_layer_rect(px, h, 31, 11, 37, 17, WOOD)           # lit front
    draw_layer_rect(px, h, 29, 9, 39, 10, NIGHT0)          # roof slab
    draw_layer_rect(px, h, 31, 8, 37, 8, NIGHT0)
    draw_layer_rect(px, h, 32, 12, 34, 14, AMBER)          # window
    px[33, 12] = AMBER_LT + (255,)
    px[32, 14] = AMBER_DK + (255,)
    draw_layer_rect(px, h, 35, 12, 36, 15, DIRT_DK)        # door
    px[37, 13] = AMBER_LT + (255,)
    px[38, 16] = NIGHT0 + (255,)
    px[28, 11] = NIGHT0 + (255,)
    px[40, 11] = NIGHT0 + (255,)

    # Grass cap.
    draw_layer_rect(px, h, 2, 18, 45, 18, GRASS)
    draw_layer_rect(px, h, 3, 19, 44, 19, GRASS_DK)
    draw_layer_rect(px, h, 4, 18, 18, 18, GRASS_LT)
    for x, y in [(5, 17), (11, 17), (15, 17), (25, 17), (28, 17), (41, 17), (44, 18)]:
        px[x, y] = GRASS_LT + (255,)

    # Dirt body, tapering down.
    rows = [
        (20, 2, 45), (21, 4, 43), (22, 6, 41), (23, 9, 38),
        (24, 12, 35), (25, 15, 32), (26, 18, 29), (27, 21, 26), (28, 23, 24),
    ]
    for y, x0, x1 in rows:
        draw_layer_rect(px, h, x0, y, x1, y, DIRT)
    for y, x0, x1 in rows:
        if x1 - x0 > 6:
            draw_layer_rect(px, h, x1 - 4, y, x1, y, DIRT_DK)
    for x, y in [(5, 20), (9, 21), (14, 20), (28, 20), (35, 20), (40, 21),
                 (12, 22), (18, 23), (27, 23), (33, 22), (22, 25), (25, 21)]:
        px[x, y] = DIRT_LT + (255,)
    for x, y in [(8, 21), (17, 21), (31, 23), (24, 24), (20, 25)]:
        px[x, y] = DIRT_DK + (255,)
    for x, y in [(10, 21), (11, 21), (32, 21), (33, 21), (19, 24)]:
        px[x, y] = STONE + (255,)

    # Dangling roots and a small hanging rock: the dry part of High and Dry.
    for x, y in [(23, 29), (24, 29), (24, 30), (25, 30), (22, 30), (23, 31),
                 (24, 32), (26, 31), (25, 33), (23, 34), (24, 35)]:
        px[x, y] = DIRT_DK + (255,)
    for x, y in [(27, 30), (28, 32), (27, 33)]:
        px[x, y] = DIRT + (255,)
    for x, y in [(18, 30), (19, 31)]:
        px[x, y] = DIRT_DK + (255,)
    return layer


WHALE = whale_layer()
ISLAND = island_layer()


def make_icon():
    g = 64
    img = Image.new("RGB", (g, g), NIGHT1)
    px = img.load()

    draw_rect(px, g, 0, 0, 63, 4, NIGHT0)
    draw_rect(px, g, 0, 5, 63, 16, NIGHT1)
    draw_rect(px, g, 0, 17, 63, 45, NIGHT2)

    for x, y, c in [(6, 8, STAR), (12, 4, MINT), (19, 11, STAR), (5, 20, MINT),
                    (16, 18, CREAM), (26, 7, STAR), (33, 12, MINT), (8, 33, STAR),
                    (3, 40, MINT), (57, 42, MINT), (61, 8, MINT), (42, 4, STAR),
                    (38, 15, MINT)]:
        px[x, y] = c

    # Crescent moon
    for y in range(g):
        for x in range(g):
            if (x - 53.2) ** 2 + (y - 9.3) ** 2 <= 4.6 ** 2 and \
               (x - 55.3) ** 2 + (y - 7.8) ** 2 > 4.1 ** 2:
                px[x, y] = AMBER

    # Sea far below.
    draw_rect(px, g, 0, 48, 63, 63, SEA0)
    for y, x0, x1, c in [(50, 2, 10, SEA1), (50, 26, 36, SEA1), (50, 48, 61, SEA1),
                         (53, 14, 22, SEA1), (53, 38, 46, SEA1), (53, 54, 60, SEA1),
                         (56, 4, 12, SEA1), (56, 24, 34, SEA1), (56, 46, 56, SEA1),
                         (59, 18, 28, SEA1), (59, 38, 44, SEA1), (59, 53, 62, SEA1),
                         (62, 6, 16, SEA1), (62, 30, 40, SEA1), (62, 50, 58, SEA1)]:
        draw_rect(px, g, x0, y, x1, y, c)
    for x, y, c in [(28, 51, AMBER_DK), (33, 53, AMBER_DK), (30, 55, AMBER_DK),
                    (36, 51, AMBER_DK), (34, 57, AMBER_DK), (25, 54, AMBER_DK),
                    (31, 60, AMBER_DK), (38, 60, AMBER_DK)]:
        px[x, y] = c

    img.paste(ISLAND, (8, 5), ISLAND)
    return img.resize((512, 512), Image.Resampling.NEAREST)


def tracked_text(draw, x, y, text, fnt, fill, tracking=0):
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill, anchor="lt")
        x += draw.textlength(ch, font=fnt) + tracking


def draw_text_block(img):
    draw = ImageDraw.Draw(img)
    x = 64
    eyebrow_font = font(20, weight=600, opsz=24, width=90)
    tracked_text(draw, x, 130, "AMBERGRIS  /  SKYBLOCK  /  AFTER BEDTIME",
                 eyebrow_font, AMBER, tracking=2.0)

    title_font = font(118, weight=800, opsz=96, width=92)
    draw.text((x - 4, 168), "High", font=title_font, fill=CREAM, anchor="lt")
    draw.text((x - 4, 274), "and Dry", font=title_font, fill=CREAM, anchor="lt")

    tag_font = font(33, weight=500, opsz=36, width=96)
    draw.text((x, 420), "The sea is down there.", font=tag_font, fill=AMBER, anchor="lt")
    draw.text((x, 460), "The machines are up here.", font=tag_font, fill=AMBER, anchor="lt")

    meta_font = font(20, weight=500, opsz=24, width=92)
    meta = "75 MODS   /   MINECRAFT 1.21.1   /   NEOFORGE   /   8 GB"
    tracked_text(draw, x, 534, meta, meta_font, MINT, tracking=1.2)


def make_banner():
    gw, gh = 160, 90
    grid = Image.new("RGB", (gw, gh), NIGHT1)
    px = grid.load()

    draw_rect(px, gw, 0, 0, gw - 1, 4, NIGHT0)
    draw_rect(px, gw, 0, 5, gw - 1, 15, NIGHT1)
    draw_rect(px, gw, 0, 16, gw - 1, 77, NIGHT2)

    stars = [(7, 8, STAR), (16, 5, MINT), (25, 11, STAR), (34, 7, CREAM),
             (43, 13, MINT), (52, 5, STAR), (61, 11, MINT), (70, 8, STAR),
             (78, 18, MINT), (86, 9, MINT), (93, 15, STAR), (104, 5, MINT),
             (112, 9, CREAM), (120, 4, MINT), (126, 16, STAR), (154, 33, MINT),
             (156, 44, STAR), (94, 24, STAR), (151, 50, MINT), (89, 31, MINT),
             (69, 28, MINT), (76, 40, STAR), (58, 22, MINT), (48, 28, MINT),
             (38, 19, STAR), (28, 25, MINT), (18, 36, STAR), (9, 27, MINT),
             (80, 58, MINT), (87, 68, STAR), (153, 62, MINT), (146, 69, STAR),
             (155, 73, MINT), (74, 49, MINT), (60, 41, STAR), (49, 53, MINT)]

    for x, y, c in stars:
        px[x, y] = c

    # Crescent moon, clear of the island and the type.
    for y in range(0, 24):
        for x in range(138, 159):
            if (x - 148.8) ** 2 + (y - 10.0) ** 2 <= 5.8 ** 2 and \
               (x - 151.4) ** 2 + (y - 8.3) ** 2 > 5.2 ** 2:
                px[x, y] = AMBER

    # Sea far below.
    draw_rect(px, gw, 0, 78, gw - 1, gh - 1, SEA0)
    waves = [(81, 4, 18, SEA1), (81, 42, 56, SEA1), (81, 78, 94, SEA1), (81, 118, 136, SEA1),
             (81, 148, 158, SEA1), (84, 18, 32, SEA1), (84, 60, 78, SEA1),
             (84, 102, 118, SEA1), (84, 138, 154, SEA1), (87, 2, 14, SEA1),
             (87, 36, 50, SEA1), (87, 86, 100, SEA1), (87, 120, 132, SEA1),
             (88, 142, 158, SEA1)]
    for y, x0, x1, c in waves:
        draw_rect(px, gw, x0, y, x1, y, c)
    for y, x0, x1 in [(80, 92, 100), (83, 104, 112), (85, 94, 102), (79, 82, 90),
                      (86, 128, 136), (82, 62, 70)]:
        draw_rect(px, gw, x0, y, x1, y, SEA2)

    # Small floating stones to give the island some company.
    for x, y, c in [(93, 37, DIRT), (94, 38, DIRT_DK), (95, 37, GRASS_DK),
                    (153, 41, DIRT), (154, 42, DIRT_DK), (155, 41, DIRT_LT),
                    (91, 63, STONE), (92, 64, STONE), (90, 64, STONE),
                    (150, 67, STONE), (151, 68, STONE)]:
        px[x, y] = c

    # Sky whale below the island, above the far sea.
    grid.paste(WHALE, (86, 38), WHALE)
    # Island with its tree and lit workshop.
    grid.paste(ISLAND, (98, 12), ISLAND)

    # Amber glints on the sea, matching the moon and the lamp.
    for x, y in [(116, 81), (122, 83), (118, 85), (126, 82), (130, 84),
                 (124, 87), (134, 86), (140, 88), (141, 82), (147, 80),
                 (112, 86), (136, 83)]:
        px[x, y] = AMBER_DK

    img = grid.resize((1280, 720), Image.Resampling.NEAREST)
    draw_text_block(img)
    return img


if __name__ == "__main__":
    icon = make_icon()
    icon.save(ROOT / "pack-icon.png")
    banner = make_banner()
    banner.save(ROOT / "pack-banner.png")
    print("wrote", ROOT / "pack-icon.png", ROOT / "pack-banner.png")
