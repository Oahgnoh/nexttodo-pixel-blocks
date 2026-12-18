"""Candidate pixel backgrounds for the Pixel Blocks theme.

Design rules (pixel君):
  - 1024x1024, 4px cells => never magnified by NextTodo's cover rendering.
  - Low saturation, low local contrast: the background is a stage, not the subject.
  - Light and dark are generated in pairs; NextTodo veils them with 30% white
    / 35% black respectively, so colours are tuned to survive that veil.
  - Deterministic hash noise: reproducible, no external assets, all original.
"""
import os
import struct
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "backgrounds")


def write_png(path, size, pixels):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    raw = bytearray()
    for row in pixels:
        raw.append(0)
        for c in row:
            raw.extend(c)
    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff))
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)


def expand(grid, cell=4):
    out = []
    for row in grid:
        line = []
        for c in row:
            line.extend([c] * cell)
        for _ in range(cell):
            out.append(list(line))
    return out


def noise(x, y, seed):
    h = (x * 73856093) ^ (y * 19349663) ^ (seed * 83492791)
    h ^= h >> 13
    return (h & 0xffff) / 0xffff


def brighten(c, d):
    return tuple(max(0, min(255, v + d)) for v in c)


def pick(pal, t):
    """Pick a palette entry from t in [0,1], clamped against float rounding."""
    return pal[min(len(pal) - 1, int(t * len(pal)))]


# ---------------------------------------------------------------- stone ----
# The current default. Staggered low-saturation stone bricks with a one-cell
# top bevel. Kept as a baseline to compare the new candidates against.
STONE_L = [(206, 200, 186), (212, 206, 193), (200, 194, 180), (215, 209, 197)]
STONE_D = [(49, 47, 43), (54, 52, 47), (45, 43, 40), (58, 55, 50)]


def stone(n, light):
    pal = STONE_L if light else STONE_D
    mortar = (190, 184, 170) if light else (38, 36, 33)
    rows = []
    for y in range(n):
        row = []
        course = y // 16
        off = (course % 2) * 16
        for x in range(n):
            if y % 16 == 0 or y % 16 == 15 or (x + off) % 32 == 0:
                row.append(mortar)
            else:
                bx = (x + off) // 32
                c = pick(pal, noise(bx, course, 7 if light else 11))
                row.append(brighten(c, 6) if y % 16 == 1 else c)
        rows.append(row)
    return rows


# --------------------------------------------------------------- planks ----
# Warm oak boards: horizontal planks, a dark seam between courses, a couple
# of short grain strokes per board. Cosy but muted so text stays readable.
PLANK_L = [(206, 186, 148), (212, 193, 156), (199, 179, 141), (216, 197, 161)]
PLANK_D = [(64, 55, 42), (70, 60, 46), (58, 50, 38), (75, 64, 49)]


def planks(n, light):
    pal = PLANK_L if light else PLANK_D
    seam = (150, 132, 102) if light else (36, 31, 24)
    grain = (188, 167, 130) if light else (48, 41, 31)
    rows = []
    for y in range(n):
        row = []
        board = y // 16
        inboard = y % 16
        for x in range(n):
            if inboard == 0:
                row.append(seam)
                continue
            c = pick(pal, noise(0, board, 3 if light else 5))
            # short horizontal grain strokes on two rows of each board
            if inboard in (5, 11) and int(noise(x // 6, board, 13) * 9) == 0:
                c = grain
            row.append(c)
        rows.append(row)
    return rows


# --------------------------------------------------------------- gravel ----
# Fine pixel gravel: 4px speckles in neutral grey-brown, a few darker stones.
# Busy up close but visually average to a calm flat field from normal distance.
GRAVEL_L = [(202, 198, 188), (210, 206, 196), (194, 190, 180), (216, 212, 202)]
GRAVEL_D = [(52, 50, 46), (58, 56, 51), (46, 44, 41), (63, 60, 55)]


def gravel(n, light):
    pal = GRAVEL_L if light else GRAVEL_D
    dark = (168, 163, 152) if light else (36, 34, 31)
    rows = []
    for y in range(n):
        row = []
        for x in range(n):
            c = pick(pal, noise(x, y, 17 if light else 19))
            if noise(x, y, 23) > 0.93:
                c = dark
            row.append(c)
        rows.append(row)
    return rows


# ---------------------------------------------------------------- grass ----
# A restrained take on the classic grass-block top: sage-green speckles with
# sparse darker tufts. No dirt slabs, no saturated green - it nods to the
# Minecraft grass top without becoming the loud full-screen lawn we rejected.
GRASS_L = [(150, 174, 110), (158, 182, 118), (142, 166, 103), (164, 188, 125)]
GRASS_D = [(50, 70, 40), (56, 77, 45), (44, 62, 35), (61, 83, 49)]


def grass(n, light):
    pal = GRASS_L if light else GRASS_D
    tuft = (132, 158, 96) if light else (42, 60, 34)
    rows = []
    for y in range(n):
        row = []
        for x in range(n):
            c = pick(pal, noise(x, y, 29 if light else 31))
            # very sparse 2x2 darker tufts, low contrast so no visible grid
            cx, cy = x // 8, y // 8
            h = noise(cx, cy, 37 if light else 41)
            if h > 0.86 and (x % 8) in (2, 3) and (y % 8) in (2, 3):
                c = tuft
            row.append(c)
        rows.append(row)
    return rows


# ---------------------------------------------------------------- stars ----
# A night-sky nod that is subtle enough for a task list: misty blue field with
# sparse pixel stars (dark mode), pale cloud specks (light mode). The sparkle
# lives in the corners of attention, not across the reading area.
STAR_L = [(206, 214, 222), (212, 219, 227), (200, 209, 218), (217, 224, 231)]
STAR_D = [(32, 38, 54), (37, 43, 60), (28, 34, 48), (42, 48, 66)]


def stars(n, light):
    # Smooth, very low-contrast field (large noise scale) so there is no
    # visible grid; sparse plus-shaped pixel stars as the only sparkle.
    base = pick(STAR_L if light else STAR_D, 0.35 if light else 0.3)
    haze = pick(STAR_L if light else STAR_D, 0.6 if light else 0.55)
    spark = (236, 240, 246) if light else (188, 206, 240)
    spark_px = set()
    for gy in range(n // 8):
        for gx in range(n // 8):
            if noise(gx, gy, 53) > 0.90:
                sx, sy = gx * 8 + 3, gy * 8 + 3
                for dx, dy in ((0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)):
                    spark_px.add((sx + dx, sy + dy))
    rows = []
    for y in range(n):
        row = []
        for x in range(n):
            t = noise(x // 16, y // 16, 43 if light else 47)
            c = haze if t > 0.82 else base
            if (x, y) in spark_px:
                c = spark
            row.append(c)
        rows.append(row)
    return rows


CANDIDATES = {
    "stone": stone,     # current default, kept for comparison
    "planks": planks,
    "gravel": gravel,
    "grass": grass,
    "stars": stars,
}

for name, func in CANDIDATES.items():
    for mode, light in [("day", True), ("night", False)]:
        grid = func(256, light)
        write_png(os.path.join(OUT, f"{name}-{mode}.png"), 1024, expand(grid))

print("generated:", ", ".join(f"{n}.day/night" for n in CANDIDATES))
for name in CANDIDATES:
    for mode in ("day", "night"):
        p = os.path.join(OUT, f"{name}-{mode}.png")
        print(f"  {p}  {os.path.getsize(p) // 1024} KB")
