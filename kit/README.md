# Kit add-ons (copy over a fresh style-short kit)
- `scripts/render.mjs`, `scripts/stills.mjs`: patched to use the pre-installed Chromium with `gl: 'swangle'` (no GPU)
  and to mux the voice with `--audio`. Check `browserExecutable` points at your Chromium.
- `src/Film.tsx`: registers the Arabic caption font `CairoAR` from `public/fonts/Cairo-Black-arabic.woff2`.
- `public/fonts/`: Cairo Black, Arabic subset (SIL Open Font License, `OFL-Cairo.txt`).
- `films/refs/`: draws the character sheets in `assets/characters` (register in `src/films/index.ts`).
