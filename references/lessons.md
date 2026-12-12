# Lessons from the first film («الساعة التي تعدّ إلى الخلف», 67 s, horror)

## Look
- Cast: round white head, black body and limbs, clear eyes. For anything not childish: `blush: false`, no hat; set
  hair to the skin colour so no dark tuft shows. A hero and his double share spec and seed (CHAR_04).
- Sitting in bed: stand the billboard lower so the mattress hides the legs.
- Night brightness: the reference measured ~0.30 mean; grade exposure 1.0 gave 0.06. Start night grades at 2–2.5.
  One motivated light per place (a red clock, a strip under a door, a bulb). Keep bulb flicker shallow: deep dips
  measure as cuts.
- Framing: face close-up = camera 1.2–1.5 m from the head at fov 38–40; small prop close-up ≈ 0.6 m. Check the camera
  never ends behind a wall or door and a door never fills the frame.
- Arabic captions: Cairo Black (`@fontsource/cairo`, arabic 900, woff2, SIL OFL) in `public/fonts`, registered as
  `CairoAR` in `Film.tsx`; one word at a time at ~70% height.

## Rendering without a GPU
- Point `scripts/stills.mjs` and `scripts/render.mjs` at the pre-installed Chromium (`browserExecutable`) with `gl: 'swangle'`.
- Always `--concurrency 1`: two workers turned the picture white after 5 s.
- Quality 0: ~50 min per 60 s on 2 cores. Run in the background, poll in steps under 10 minutes; a render left running
  when the reply ends or the session pauses gets killed: check and restart.
- Work on stills and contact sheets; full renders only to measure a round.
- Files over 30 MB can't be sent: also send a 720p copy.

## Arabic timing without Whisper
- `scripts/words_ar.py`: silencedetect (-35 dB, 0.18 s), words laid over the speech in order, spread by letters.
- For a hand-tuned film, pin phrases to their speech stretches (anchor by order and length), then lock `W` with
  `at(word, n)`. Close, not exact: say so.
- Section headers like `[00:00-00:03 | ...]` and stage directions in the script get read aloud by the voice; point
  them out before the user generates.

## Score of the first film (v3)
look 6, motion 6, pace 6, captions 7, sound 4 (voice only), story 8. Mean brightness 0.20 (reference 0.30): next
time push night grades higher from the start.
