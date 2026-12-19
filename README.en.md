Pixel Blocks is a blocky pixel-art theme: square-cornered cards, hard edges, blocky checkboxes and a pixel font with Simplified Chinese — like returning to your first spawn point.

Five backgrounds are switchable at any time — stone, oak planks, fine gravel, sage grass and starry night — and the theme colour changes with the background: primary buttons, checkboxes, today's date, selected rows and sidebar items all adopt that background's matching colours.

Pick "Pixel Blocks" in Settings → Appearance, then choose a background under Theme options → Background below it. The light "Daytime" and dark "Cave" palettes follow your system, and your choice is stored on this device.

It includes 23 replacement icons and three 8-bit sounds, and is based on the built-in plain theme so text size and interface language follow NextTodo automatically.

## Five backgrounds

| Background | Matching colour | Character |
|---|---|---|
| Stone (default) | Grass green | A quiet pixel stone wall, the most restrained |
| Oak planks | Warm amber | Warm wood grain, the least distracting |
| Fine gravel | Slate blue | Neutral grey-blue grain, the calmest |
| Sage grass | Fresh green | Low-saturation grass pixels, the most recognisable |
| Starry night | Indigo | Smooth night sky with cross-shaped pixel stars |

Every background has a light and a dark version, with text staying legible under the veil. Switching the background also switches the theme colours.

## Using it

- **Pick the theme**: Settings → Appearance → Pixel Blocks
- **Change the background**: Theme options → Background below the theme, five choices
- **Completion sound**: choose "Theme sound" in Settings → Completion sound to hear it
- **Unlock and clear sounds**: turn on "Other theme sounds" under completion sounds; off by default
- **Dark mode**: follows your system, no separate setting

## What's inside

- Light "Daytime" and dark "Cave" palettes
- 23 replacement icons and a pixel font with Simplified Chinese (Ark Pixel 12px, OFL licensed)
- Five original 1024px pixel backgrounds, each with a light and a dark version
- Three 8-bit sounds for done, unlocked and cleared
- Square-cornered cards, hard shadows, blocky checkboxes, a block calendar and a burst completion animation

It is based on the built-in plain theme, so light and dark, text size and interface language follow NextTodo automatically — no stylesheet of its own beyond colours, font and icons.

## Changelog

- **v1.4.0**: Intro pages rewritten to NextTodo's conventions, with three real-effect screenshots added
- **v1.3.0**: Switchable backgrounds with theme colours that follow the background
- **v1.2.0**: Low-saturation stone backdrop, gem and header removed, accents moved to selection states
- **v1.1.0**: Unified sidebar/content/card colour scale and sharper textures
- **v1.0.0**: First release

## Development

You need Node.js 22.12 or later.

1. `npm install`
2. `npm run build` makes `dist/nexttodo-pixel-blocks-1.4.0.zip` (the name follows `version` in `plugin.json`; `dist/plugin.zip` is also made for releases)
3. In NextTodo, pick the versioned package in Settings → Plugins → Add plugin → Install from file to try it
4. Leave `npm run dev` running and turn on Developer mode at the bottom of Settings → Plugins; changes reload within seconds. On a phone, build and install from the file after every change.

`npm run check -- --strict` checks installation rules and the community list's conventions; a theme that fails contrast is reported here.

Theme values live in `themes` in `plugin.json`. Background switching is the `background` option in `themes[0].options`: each choice overrides `images` plus `accent`/`selection`/`on-selection` in both light and dark. Assets are in `assets/`: `icons/` for replacements, `images/` for backgrounds, `sounds/` for audio, `fonts/` for the font, and `screenshots/` for the intro images. Icons and sounds come from `tools/generate-assets.py`, the five backgrounds from `tools/generate-backgrounds.py`; rerun them after changing a texture. Check each palette's contrast with `tools/check-options-contrast.py`, and retake the screenshots with `tools/make-screenshots.py`.

## Releasing

The repository needs to be public for others to install from GitHub.

1. Change `version` in `plugin.json` and commit; keep `package-lock.json` and commit it too.
2. Tag and push; the tag's message is what's new: `git tag -a v1.4.0 -m "What's new"`, `git push origin v1.4.0`.
3. GitHub Actions checks it and makes a Release with `plugin.zip`. Anyone can then install it by pasting the repository's address in Add plugin, and it updates itself daily.
4. To be on the community list, update to the newest check tool with `npm i -D @nexttodo/plugin@latest` before tagging, publish once `npm run check -- --strict` has nothing to say, then open a PR to [nexttodo-plugins](https://github.com/JunieXD/nexttodo-plugins). A change to the name, description or screenshots also needs a PR to update your entry there.

## Commands

| Command | What it does |
|---|---|
| `npm run dev` | Builds again whenever a file changes, for NextTodo's developer mode at `http://127.0.0.1:5174` |
| `npm run build` | Checks the types and makes `dist/nexttodo-pixel-blocks-<version>.zip` plus `dist/plugin.zip` for releases |
| `npm run check` | Checks the plugin package; with `-- --strict`, convention failures count too, as on the community list |

## License

The theme's own assets are original. The bundled font is Ark Pixel 12px Prop zh-Hans, used under the SIL Open Font License 1.1; see `assets/fonts/OFL.txt`.
