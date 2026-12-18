import os
import struct
import wave
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def ensure(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)

def write_svg(name, rows):
    path = os.path.join(ROOT, "assets", "icons", name + ".svg")
    ensure(path)
    parts = []
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch == "#":
                parts.append(f"M{x*2} {y*2}h2v2h-2z")
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" '
           'shape-rendering="crispEdges"><path fill="currentColor" d="'
           + "".join(parts) + '"/></svg>')
    with open(path, "w", encoding="utf-8") as f:
        f.write(svg)

def write_png(path, w, h, pixels, alpha=False):
    """Write a PNG. alpha=True uses RGBA (color type 6), otherwise RGB."""
    ensure(path)
    n = 4 if alpha else 3
    raw = bytearray()
    for row in pixels:
        raw.append(0)  # filter: none
        for px in row:
            raw.extend(px[:n])
    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff))
    out = b"\x89PNG\r\n\x1a\n"
    out += chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6 if alpha else 2, 0, 0, 0))
    out += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    out += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(out)

def solid(w, h, color):
    return [[color for _ in range(w)] for _ in range(h)]

ICONS = {
    "add": ["........", "...##...", "...##...", ".######.", ".######.", "...##...", "...##...", "........"],
    "attachment": ["...##...", "..#..#..", "..#..#..", ".##..#..", ".#..##..", ".#..#...", "..####..", "........"],
    "back": ["........", "..#.....", ".##.....", "########", ".##.....", "..#.....", "........", "........"],
    "calendar": [".######.", ".#....#.", ".#.##.#.", ".#....#.", ".#.##.#.", ".#....#.", ".######.", "........"],
    "close": ["........", ".##..##.", "..####..", "...##...", "...##...", "..####..", ".##..##.", "........"],
    "delete": ["..####..", "...##...", ".######.", ".#....#.", ".#....#.", ".#....#.", ".######.", "........"],
    "done": ["........", "......#.", ".....##.", "..#..#..", ".####...", "..##....", "........", "........"],
    "due": ["..####..", ".#....#.", ".#.##.#.", ".#..##..", ".#....#.", ".#....#.", "..####..", "........"],
    "filter": ["########", ".######.", "..####..", "...##...", "...##...", "........", "........", "........"],
    "folder": [".###....", ".#..#...", ".#######", ".#....#.", ".#....#.", ".#....#.", ".######.", "........"],
    "graph": ["..##....", ".#..#...", "..##....", "....##..", "...#..#.", "....##..", "........", "........"],
    "list": [".##.###.", ".##.###.", "........", ".##.###.", ".##.###.", "........", ".##.###.", "........"],
    "more": ["........", ".##.....", ".##.....", "........", ".##.....", "........", ".##.....", "........"],
    "next": ["........", ".....#..", "....##..", "########", "....##..", ".....#..", "........", "........"],
    "people": ["..##....", ".####...", ".####...", "....#...", ".######.", ".######.", ".#....#.", "........"],
    "plugins": [".###.###", "########", "########", "..####..", "..####..", "########", ".###.###", "........"],
    "reminder": ["..###...", ".#####..", ".#####..", ".#####..", ".#####..", ".#...#..", "..###...", "........"],
    "repeat": [".####...", ".#......", ".#.####.", "###..#..", "...###..", ".....#..", ".####...", "........"],
    "search": [".####...", ".#..#...", ".#..#...", ".####...", "..##....", "..##....", "........", "........"],
    "settings": ["..##....", ".####...", "##..##..", ".####...", "..##....", "..##....", "........", "........"],
    "start": ["........", "..#.....", "..##....", "..###...", "..####..", "..###...", "..##....", "..#....."],
    "tag": [".###....", ".#..#...", ".#######", ".#....#.", ".#######", "........", "........", "........"],
    "undo": ["........", ".#......", ".##.....", "########", ".##.....", ".#......", "........", "........"],
}
for name, rows in ICONS.items():
    write_svg(name, rows)

icon_svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" '
            'shape-rendering="crispEdges"><path fill="#5E8C1A" d="'
            'M0 2h16v12H0z"/><path fill="#79B62C" d="'
            'M0 2h16v2H0zM2 4h2v2H2zM6 4h2v2H6zM10 4h2v2h-2zM14 4h2v2h-2z"/>'
            '<path fill="#8C6239" d="M2 8h2v2H2zM10 8h2v2h-2zM6 10h2v2H6z"/>'
            '<path fill="#6E4A28" d="M4 10h2v2H4zM12 10h2v2h-2zM0 12h2v2H0zM8 12h2v2H8z"/>'
            '</svg>')
with open(os.path.join(ROOT, "icon.svg"), "w", encoding="utf-8") as f:
    f.write(icon_svg)

# --- Background: quiet pixel stone ------------------------------------------
# NextTodo covers the whole page with this image (no repeat) and veils it with
# 30% white / 35% black. Full-saturation grass read as too loud and made the
# background the subject. This texture steps back to low-saturation stone
# bricks: still unmistakably pixel-blocks, but a quiet stage for tasks.
# 1024px with 4px cells is never magnified on common screens.
BRICK_LIGHT = [(206, 200, 186), (212, 206, 193), (200, 194, 180), (215, 209, 197)]
BRICK_DARK = [(49, 47, 43), (54, 52, 47), (45, 43, 40), (58, 55, 50)]
MORTAR_LIGHT = (190, 184, 170)
MORTAR_DARK = (38, 36, 33)

def stone_grid(n, light):
    """n x n grid of pixel cells laid out as staggered stone bricks."""
    palette = BRICK_LIGHT if light else BRICK_DARK
    mortar = MORTAR_LIGHT if light else MORTAR_DARK
    rows = []
    for y in range(n):
        row = []
        for x in range(n):
            course = y // 16
            offset = (course % 2) * 16          # stagger alternate courses
            bx = (x + offset) // 32             # brick index within course
            by = course
            if y % 16 == 0 or y % 16 == 15 or (x + offset) % 32 == 0:
                row.append(mortar)
            else:
                h = (bx * 73856093) ^ (by * 19349663) ^ (7 if light else 11)
                c = palette[abs(h) % len(palette)]
                if y % 16 == 1:                  # one-cell top bevel
                    c = tuple(min(255, v + 6) for v in c)
                row.append(c)
        rows.append(row)
    return rows

def expand(rows, cell):
    out = []
    for r in rows:
        line = []
        for c in r:
            line.extend([c] * cell)
        for _ in range(cell):
            out.append(list(line))
    return out

for mode, light in [("day", True), ("night", False)]:
    write_png(os.path.join(ROOT, "assets", "images", f"bg-{mode}.png"),
              1024, 1024, expand(stone_grid(256, light), 4))

# --- Sounds -----------------------------------------------------------------
def write_sound(path, notes, step):
    sr = 22050
    frames = []
    for freq in notes:
        n = int(sr * step)
        for i in range(n):
            t = i / sr
            v = 1.0 if (t * freq) % 1.0 < 0.5 else -1.0
            env = min(1.0, i / 120.0) * min(1.0, (n - i) / 400.0)
            frames.append(struct.pack("<h", int(v * env * 9000)))
    ensure(path)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(b"".join(frames))

write_sound(os.path.join(ROOT, "assets", "sounds", "done.wav"), [659, 784, 1047], 0.12)
write_sound(os.path.join(ROOT, "assets", "sounds", "unlock.wav"), [523, 659, 784], 0.11)
write_sound(os.path.join(ROOT, "assets", "sounds", "clear.wav"), [523, 659, 784, 1047, 1319], 0.13)
print("assets generated")
