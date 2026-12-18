"""Verify WCAG contrast for every background option's palette in both modes."""
import json


def lum(h):
    r, g, b = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = f(r), f(g), f(b)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def cr(a, b):
    la, lb = lum(a), lum(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


# Fixed colours shared by all options (from plugin.json).
LIGHT = dict(text="#201E1A", var="#4A463D", outline="#6B6558",
             error="#BA1A1A", warn="#8A5100")
DARK = dict(text="#EDEAE0", var="#B8B3A5", outline="#8A8476",
            error="#FFB4AB", warn="#FFB870")

# Five palettes: accent drives the "theme colour" swap; selection/on-selection
# are the tinted row/nav/button colours that must pass contrast.
PALETTES = {
    "stone": {
        "light": dict(accent="#285D08", selection="#E4EDD2", on="#234F06"),
        "dark": dict(accent="#8ED13A", selection="#263C10", on="#E8F0D8"),
    },
    "planks": {
        "light": dict(accent="#8A5100", selection="#F2E6D2", on="#6B3D00"),
        "dark": dict(accent="#E8A860", selection="#3A2B18", on="#F5DCC0"),
    },
    "gravel": {
        "light": dict(accent="#3A5BA9", selection="#E1E8F4", on="#273F75"),
        "dark": dict(accent="#8FB3E8", selection="#1D2B42", on="#DCE8F8"),
    },
    "grass": {
        "light": dict(accent="#2F6B0B", selection="#E0EFCE", on="#224B06"),
        "dark": dict(accent="#9AD84A", selection="#253B10", on="#E8F2D6"),
    },
    "stars": {
        "light": dict(accent="#4B4C9E", selection="#E6E5F5", on="#33346F"),
        "dark": dict(accent="#A9A8F0", selection="#252541", on="#E4E3F7"),
    },
}

# (key, min ratio) — outline is checked on selection for done tasks.
CHECKS = [("text", 4.5), ("var", 3), ("outline", 3),
          ("error", 3), ("warn", 3), ("on", 4.5)]

all_ok = True
for name, modes in PALETTES.items():
    print(f"\n[{name}]")
    for mode, base in [("light", LIGHT), ("dark", DARK)]:
        sel = modes[mode]["selection"]
        print(f"  {mode:5s} selection {sel}")
        for key, thr in CHECKS:
            fg = modes[mode]["on"] if key == "on" else base[key]
            c = cr(fg, sel)
            ok = c >= thr
            all_ok &= ok
            print(f"    {key:8s} {fg} -> {c:5.2f}  need {thr:>4}  {'OK' if ok else 'FAIL'}")

print("\n=== ALL PASS ===" if all_ok else "\n=== HAS FAILURES ===")
