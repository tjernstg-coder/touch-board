# Touch Board

A single-page, phone-friendly communication board. Tap a button and the device
speaks the phrase aloud using the browser's built-in speech synthesis.

## Usage

Open `index.html` in a mobile browser. No build step, no dependencies, works offline
once the page is loaded.

## Structure

- `index.html` — the app UI (markup, styles, tap-to-speak script)
- `manifest.json` — PWA metadata (name, icons, standalone display)
- `sw.js` — service worker, cache-first so the app runs fully offline
- `icon-*.png`, `apple-touch-icon.png` — home-screen icons
- `make_icons.py` — regenerates the icons (needs Pillow)

Each button carries its spoken phrase in a `data-speak` attribute; the script wires
every button to `speak()` on tap.

## Deploy (GitHub Pages)

1. Create an empty repo named `touch-board` at https://github.com/new (no README).
2. From this folder:
   ```
   git remote add origin https://github.com/tjernstg-coder/touch-board.git
   git push -u origin main
   ```
3. Repo → **Settings → Pages** → Source: *Deploy from a branch*, Branch: `main` / `/ (root)`.
4. After ~1 min the app is live at `https://tjernstg-coder.github.io/touch-board/`.

## Install on a phone

Open the Pages URL in the phone browser:

- **iPhone (Safari):** Share → *Add to Home Screen*
- **Android (Chrome):** ⋮ → *Install app* / *Add to Home screen*

It launches fullscreen and works with no signal once installed.
