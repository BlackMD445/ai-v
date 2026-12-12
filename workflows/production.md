# Stages 5–9: prep, script, hand-off, audio, build

## 1. Prep (stage 5)
Write `SCENES.md` from `templates/scene_template.md` and `STORYBOARD.md` from `templates/storyboard_template.md`, and send
the user a short summary in Arabic:
- **Style:** 2D characters in 3D worlds, cinematic light (or the user's).
- **Characters:** pick from `assets/characters/CHARACTERS.md` by ID; a new one gets the next free ID and a card in
  the same format. Never change a character's spec mid-film.
- **Places:** from `assets/environments/ENVIRONMENTS.md`. A place marked "built" is reused as it is; a place marked
  "prompt card" must be built in `world.ts` first (budget a round for it) or the idea moved to a built place.
- **Scenes:** count from the duration and the cut rate (about one cut every 2.5–3.5 s; 60 s ≈ 16–22 shots, many joined
  into camera moves). Each scene: time, picture, characters, camera, light, VFX, SFX, which line it carries.
- **Camera vocabulary:** dolly in/out, tracking, pan, tilt, orbit, crane up/down, top-down, handheld, snap zoom,
  whip pan. Pick by meaning (push in for dread, crane up for scale, top-down for a map or a fall).
- **VFX available in the kit** (`engine/vfx.ts`, `engine/fx2.ts`): rain, snow, embers, motes/dust, flames, puffs,
  debris, flash, blast, sparks, speed lines. Don't promise others.
- **SFX:** only if the user said yes. Pick from `audio/CATALOG.md` and write `SOUND_CUES.md` (times come later from the audio).
- **Tools available here:** list them honestly (the kit, ffmpeg, the SFX library; no image or video AI models run here).
- **Quality mode:** Standard unless the user asked (`references/quality_modes.md`).
Gate: the user says OK or asks for changes (apply only those).

## 2. Script (stage 6)
- Word budget: `python3 scripts/pace.py --duration <s> --genre <genre>`. After writing: `--script narration.txt`
  must land within ±2 s of the target.
- Write it with `templates/elevenlabs_v4_template.md` (tags the v4 model reads; Fusha; numbers written as words).
- Send it as one clean code block the user can copy straight into ElevenLabs: no timings, headers or notes inside.
- Gate: «هل توافق على النص، أم تريد تعديلاً؟» Edit only what is asked; resend the whole clean block.

## 3. Hand-off (stage 7)
Send, in this order (`templates/narration_template.md`):
1. the final text (clean block); 2. performance notes per section; 3. suggested voice (type, gender, age, tone; the
user picks the exact voice in their account); 4. settings (model Eleven v4, stability, similarity, style, speed);
5. the SFX list with approximate times (if SFX = yes); 6. the timeline (section → seconds → scenes);
7. how to send it (mp3 or wav, the whole take, no music under it); 8. the exact closing line from SKILL.md.
Then set `audio_received: no` and **stop**.

## 4. Audio (stage 8)
When a file arrives:
```
python3 scripts/audio_check.py <file> --script narration.txt --target <s> --out audio_report.md
```
- "NOT A READABLE AUDIO FILE" or a Problem line → tell the user what is wrong and ask for the file again. Nothing else moves.
- More than 2 s off → ask once: run the film to the take's length (recommended) / gentle tempo change (≤ 6%) / new take.
  Never cut speech; never speed it up past 6%.
- Word timing: with Whisper use style-short's `words.py`; without it, `scripts/words_ar.py` (silencedetect + spread by
  letters) and say the timing is close, not exact.
- Re-split the scenes on the sentence times in `audio_report.md`; put each SFX on its word (`SOUND_CUES.md` gets real times).
- Set `audio_received: yes (<file>, <seconds>)` in `project_state.md`.

## 5. Build (stage 9)
- Copy `films/starter` in the kit to `films/<name>`, or reuse the closest film (`clock` for horror interiors, `mill`
  for villages). Register it in `films/index.ts`.
- `W` (shot times) always comes from `words.json` via `at(word, n)`, never raw seconds.
- Work on stills first: `node scripts/stills.mjs <frames> --id <Film>`; contact sheet with the kit's sheet.py.
  Check: faces readable, nothing blocks the lens, brightness, captions inside the safe area, no emoji.
- Check in stages (one place at a time), fix the cause before re-rendering; no blind retries.
- Run independent work in parallel (SFX mix while stills render).
- Then `workflows/final_render.md`.
