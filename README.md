# Touch Board

A single-page, phone-friendly communication board. Tap a button and the device
speaks the phrase aloud using the browser's built-in speech synthesis.

## Usage

Open `index.html` in a mobile browser. No build step, no dependencies, works offline
once the page is loaded.

## Structure

- `index.html` — the entire app (markup, styles, and script in one file)

Each button carries its spoken phrase in a `data-speak` attribute; the script wires
every button to `speak()` on tap.
