# Stage 10: final render

**Precondition:** `project_state.md` says `audio_received: yes`. If not, stop and ask for the file.

1. **Captions:** one word, Cairo Black (`CairoAR`), y ≈ 0.705, size 92, stroke 7. Digits fall back to the Latin font.
2. **Sound mix:** write `cues.txt` from `SOUND_CUES.md` (`<seconds> <folder/id> <gain dB>`, effects 6–20 dB under the
   voice, silence before every shock; example `examples/clock_cues.txt`), then
   `python3 scripts/mix_sfx.py voice.mp3 cues.txt public/<film>/voice_mix.wav` (two-pass loudness to -14 LUFS / -2 dBTP).
   Without SFX: an empty `cues.txt` gives the voice alone at the same loudness.
3. **Render:** `node scripts/render.mjs --id <Film> --name final --quality 0 --audio --concurrency 1`
   (Draft: add `--scale 0.5`; High: `--quality 1`. The kit's default is quality 1, so always pass it.)
   Without a GPU: the local Chromium with `gl: 'swangle'`, one worker (two turned frames white). Draft/Standard: quality 0;
   High: quality 1 (motion blur, about 3–6× longer). Run in the background and poll under 10 minutes.
4. **Checks** before delivery (all must pass):
   - 1080×1920, 30 fps, length = audio length (±0.1 s);
   - no white or black frames (sample with `ffmpeg -vf blackdetect` / mean brightness);
   - loudness -14 ±1 LUFS, true peak ≤ -1.5 dBTP;
   - captions on every spoken word; nothing outside the 9:16 safe area; no emoji.
5. **Deliver:** send the MP4 (over 30 MB: also a 720p `-crf 23` copy). Update `REVISIONS.md` and `project_state.md`.
6. **Efficiency report:** `templates/efficiency_report_template.md`, real numbers only.
