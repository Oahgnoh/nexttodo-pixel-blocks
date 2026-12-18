[简体中文](README.md)

Pixel Blocks is a pixel-art theme built from squares: square-cornered cards, hard edges, blocky checkboxes, grass textures and green accents, like returning to your first spawn point.

It comes with a light "Daytime" and a dark "Cave" palette, 23 replacement icons, a pixel font with Simplified Chinese, a low-saturation pixel stone background, and three 8-bit sounds for done, unlocked and cleared.

v1.2.0: the background is now low-saturation pixel stone — a quiet stage that stays out of the way of your tasks. The empty-state gem and header band are gone; the accent moved to where your attention already is, with a grass-green selection tint on selected rows, sidebar items and pressed buttons. v1.1.0 unified the sidebar/content/card colour scale and sharpened the textures.

## Using it

Pick "Pixel Blocks" in NextTodo's Settings → Appearance. To hear a sound when you tick a task, choose "Theme sound" in Settings → Completion sound. The unlock and clear sounds need "Other theme sounds" turned on under completion sounds; it is off by default.

It is based on the built-in plain theme, so light and dark, text size and interface language follow NextTodo automatically.

## Development

You need Node.js 22.12 or later.

1. `npm install`
2. `npm run build` makes `dist/nexttodo-pixel-blocks-1.2.0.zip` (the name follows `version` in `plugin.json`; `dist/plugin.zip` is also made for releases)
3. In NextTodo, pick the versioned package in Settings → Plugins → Add plugin → Install from file to try it
4. Leave `npm run dev` running and turn on Developer mode at the bottom of Settings → Plugins; changes reload within seconds. On a phone, build and install from the file after every change.

`npm run check -- --strict` checks installation rules and the community list's conventions; a theme that fails contrast is reported here.

Theme values live in `themes` in `plugin.json`. Assets are in `assets/`: `icons/` for replacements, `images/` only for the background, `sounds/` for audio, and `fonts/` for the font. Assets are generated from pixel patterns by `tools/generate-assets.py`; rerun it after changing an icon or texture.

## Releasing

The repository needs to be public for others to install from GitHub.

1. Change `version` in `plugin.json` and commit; keep `package-lock.json` and commit it too.
2. Tag and push; the tag's message is what's new: `git tag -a v1.0.0 -m "First pixel release"`, `git push origin v1.0.0`.
3. GitHub Actions checks it and makes a Release with `plugin.zip`. Anyone can then install it by pasting the repository's address in Add plugin, and it updates itself daily.
4. To be on the community list, update to the newest check tool with `npm i -D @nexttodo/plugin@latest` before tagging, publish once `npm run check -- --strict` has nothing to say, then open a PR to [nexttodo-plugins](https://github.com/JunieXD/nexttodo-plugins).

## Commands

| Command | What it does |
|---|---|
| `npm run dev` | Builds again whenever a file changes, for NextTodo's developer mode at `http://127.0.0.1:5174` |
| `npm run build` | Checks the types and makes `dist/nexttodo-pixel-blocks-<version>.zip` plus `dist/plugin.zip` for releases |
| `npm run check` | Checks the plugin package; with `-- --strict`, convention failures count too, as on the community list |

## License

The theme's own assets are original. The bundled font is Ark Pixel 12px Prop zh-Hans, used under the SIL Open Font License 1.1; see `assets/fonts/OFL.txt`.
