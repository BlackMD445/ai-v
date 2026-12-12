# Writing the narration for ElevenLabs v4 (Eleven v4 / "v3-style" audio tags)

## Tags
ElevenLabs' expressive models read **audio tags in square brackets** placed before the words they affect. Use only
tags of these kinds, and check the current list in the user's ElevenLabs account (the tag set changes between
versions; if a tag is read aloud or ignored in a test, drop it):
- tags the user's own v4 takes used and that worked: `[whispering]` `[ominous]` `[tense]` `[calm]` `[dramatic]` `[shocked]` `[deep voice]` `[short pause]` `[dramatic pause]`
- delivery: `[whispers]` `[softly]` `[calm]` `[serious]` `[dramatic]` `[excited]` `[sad]` `[scared]` `[curious]` `[mysterious]`
- reactions: `[sighs]` `[gasps]` `[laughs]` `[nervous laugh]` `[exhales]` `[gulps]`
- pacing: `[pause]` `[short pause]` `[long pause]`, and the ellipsis `...` for a held breath; a dash `—` for a cut-off
Rules: one or two tags per sentence at most; never a tag on every line; tags in English inside the Arabic text;
no stage directions in prose (they get read aloud: «[impact] ثلاث طرقات قوية.» was spoken as words in the first film); sound effects are NOT written in the narration.

## Arabic text
- Fusha by default (or the dialect the user asked for), short sentences, one idea per sentence.
- Numbers and times as words («منتصف الليل»، «ثلاثُ طرقات»), not digits, unless the digit is meant to be read as shown.
- Add tashkeel only where a word is ambiguous to the voice (e.g. «عُدتُ» vs «عَدَدتُ»).
- First line = the hook (≤ 3 s spoken). Last line = the payoff; leave ~0.5 s of air after it.
- Size: `python3 scripts/pace.py --duration <s> --genre <genre>`.

## What the user receives (copy-ready block, nothing else inside it)
```
[whispers] لا تفتح الباب...
[scared] أنا بالداخل!
[pause]
[serious] في تلك الليلة... سمع شابٌّ صوتاً يشبه صوته تماماً.
```

## Settings to suggest (starting points; the user adjusts in their account)
| Genre | Stability | Similarity | Style | Speed |
|---|---|---|---|---|
| horror / mystery | 0.35–0.45 (Creative–Natural) | 0.75 | 0.4–0.6 | 0.9–0.95 |
| stories / history | 0.5 (Natural) | 0.75 | 0.3 | 1.0 |
| facts / challenges | 0.5–0.6 | 0.75 | 0.2–0.3 | 1.0–1.05 |
| adventure / sci-fi | 0.45 | 0.75 | 0.4 | 1.0 |
Lower stability = more expressive, less predictable. Ask for the whole take as one file (mp3 128k+ or wav), no music.
