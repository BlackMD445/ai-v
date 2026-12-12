# Example 1: horror, 60 s («الساعة التي تعدّ إلى الخلف»), a real run

This film was actually made with this workflow (before the stages were formalised). Real numbers below.

## Stages 1–4 (the answers)
- Duration: 60 s · SFX: chosen later (none mixed in v3) · Genre: رعب
- Idea chosen: «الساعة التي تعدّ إلى الخلف»: a young man alone hears his own voice behind his door at midnight;
  the clock counts back to 00:00 and the night repeats; he finally opens the door, his double walks out, and the
  knocks start again from inside the wall.
- First 3 s: red clock 00:00 + three knocks inside the wall + a whisper «لا تفتح الباب... أنا بالداخل!»

## Stage 5: prep
- Characters: CHAR_04 ×2 (the hero and his double, same spec and seed).
- Places: ENV_04_old_house (bedroom, corridor, front door, dark room). Prop: PROP_01 red clock, PROP_04 door.
- 11 beats → 19 shots, ~22 cuts. Cameras: slow dolly in on the clock, fast tracking down the corridor, handheld
  creep in the dark room, locked-off on the door, snap zoom on the digits.
- VFX: dust motes, light strip under the door, bulb flicker. Quality: Standard.

## Stage 6: the script (the user wrote it; 116 words)
`python3 scripts/pace.py --script script.txt --genre horror` → 62.3–71.3 s estimated. Real take: 66.85 s.
Hand-off note that mattered: «[impact] ثلاث طرقات قوية.» is a sound, not a line, and the voice read it aloud.

## Stage 7 → 8: the audio gate
The film was not rendered with sound until the user's take arrived (Eleven v4, a dramatic bass male voice).
`scripts/audio_check.py voice.mp3 --script script.txt --target 60`:
```
Length: 66.85 s (target 60 s, +6.8 s)
Speech: 47.7 s in 42 stretches
Loudness as received: -24.24 LUFS, true peak -3.17 dBTP
6.8 s long: ask the user ...
Pace: 116 words, 104 words a minute over the whole take
```
The user chose "run the film to the take's length": 67 s. No word was cut, no speed-up.

## Stages 9–10
- Word times: silencedetect anchors per phrase (no Whisper here); `W` re-locked with `at(word, n)`.
- Render: software GL, one worker, ~55 min. Mixed to -14.4 LUFS, -1.8 dBTP. 1080×1920, 18 MB.
- Rounds: brightness 0.144 → 0.20 (night exposure 1.0 → 2.4), false cuts from bulb flicker removed, door shots reframed.
- Score: look 6, motion 6, pace 6, captions 7, sound 4, story 8.

## Efficiency report (as delivered)
| | |
|---|---|
| Duration | 67.05 s (voice 66.85 s) |
| Shots / cuts | 19 / ~22 |
| Reused | CHAR_04 twice (one spec), one set for all four places |
| Quality | Standard (quality 0) |
| Render | ~55 min per full render, 3 full renders |
| Not possible here | Whisper (caption timing close, not exact); SFX were listed, not mixed (the library now exists) |
