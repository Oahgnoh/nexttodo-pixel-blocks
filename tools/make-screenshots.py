"""Retake the intro screenshots with headless Edge.

Usage: python tools/make-screenshots.py
Each screenshot shows a simulated NextTodo desktop window with one of the
theme's backgrounds, rendered from tools/screenshot.html.
"""
import os
import subprocess
import tempfile

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EDGE_CANDIDATES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]
EDGE = next((p for p in EDGE_CANDIDATES if os.path.isfile(p)), None)
if not EDGE:
    raise SystemExit("Edge not found; cannot retake screenshots.")

SHOTS = [
    ("stone-day", "stone-day"),
    ("planks-day", "planks-day"),
    ("stars-night", "stars-night"),
]
OUT = os.path.join(ROOT, "screenshots")
os.makedirs(OUT, exist_ok=True)
page = os.path.join(ROOT, "tools", "screenshot.html").replace("\\", "/")

for name, key in SHOTS:
    dest = os.path.join(OUT, f"{name}.png")
    with tempfile.TemporaryDirectory(prefix="pixelshot-") as profile:
        cmd = [
            EDGE, "--headless=new", "--disable-gpu", "--no-sandbox",
            "--hide-scrollbars", "--force-device-scale-factor=1",
            f"--user-data-dir={profile}",
            "--window-size=1200,700",
            f"--screenshot={dest}",
            f"file:///{page}#{key}",
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # Headless Edge captures the whole window while the page viewport is a
    # little smaller. The page paints the area outside the viewport magenta,
    # so we can crop precisely to the real content.
    with Image.open(dest) as im:
        w, h = im.size
        px = im.convert("RGB")
        MAGENTA = (255, 0, 255)
        def is_bg(c):
            return c == MAGENTA
        last_x, last_y = 0, 0
        for x in range(w):
            if any(not is_bg(px.getpixel((x, y))) for y in range(0, h, 5)):
                last_x = x
        for y in range(h):
            if any(not is_bg(px.getpixel((x, y))) for x in range(0, w, 5)):
                last_y = y
        if last_x < w - 1 or last_y < h - 1:
            im.crop((0, 0, last_x + 1, last_y + 1)).save(dest)
            print(f"  cropped {w}x{h} -> {last_x + 1}x{last_y + 1}")
    print(f"{name}: {os.path.getsize(dest)} bytes -> {dest}")
