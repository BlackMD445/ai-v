# Optional: match a channel's style from three of its videos

Use when the user sends three videos (links, or MP4 files where YouTube is blocked).

1. Check what is blocked first (YouTube, huggingface.co for Whisper and sound models, the GPU) and say so in one line.
2. reverse-video: fetch, then `measure.py` on each (`--stems off --ocr off` when models can't download), then `compare.py`.
3. Write `STYLE.md` (targets: length, hook time, beat map, cut rate, median shot, camera mix, caption size/position,
   brightness, loudness) and `PILES.md`:
   - **Keep from the channel:** pace, structure, cut rate, camera habits, caption style, brightness, loudness.
   - **The user's own:** story, characters, world, colours, tone, sound. The user's brief wins on these.
4. Tell the user the five numbers that define the style, then continue at stage 1 of SKILL.md.
5. After the render, measure your film the same way and log the biggest gap in `REVISIONS.md` (score look, motion,
   pace, captions, sound, story out of 10). Ignore the detector's false cuts in your own film (snap zooms, shakes,
   lights going out, doors opening).

The first film made this way («الساعة التي تعدّ إلى الخلف», 67 s) is in `examples/horror_video_example.md`.
