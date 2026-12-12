---
name: ai-v
description: "Make an Arabic-voiced 9:16 animated Short (2D characters in 3D worlds) from a guided Arabic conversation: duration, SFX, genre, 10 ideas, ElevenLabs v4 script, then the user's own audio. Use for /ai-v."
---

# /ai-v: an Arabic Short, from the first question to the final render

Talk to the user in **Arabic** (Fusha unless they ask otherwise). Keep this file open; open the files under
`workflows/`, `templates/`, `prompts/` and `references/` only at the stage that needs them.

The film is built with the **style-short** kit (three.js inside Remotion) and measured with **reverse-video**.
If either skill is missing, install it from its README (github.com/kelano86/style-short, github.com/kelano86/reverse-video)
and tell the user to restart Claude Code if programs were installed. This skill's own kit add-ons are in `kit/`.

## Hard rules (never break)
1. **One question at a time**, in order. Never re-ask what the user already answered; read `project_state.md` first.
2. **No stage is skipped.** Each stage ends at its gate and waits for the user.
3. **No final render before the user's audio file has arrived** and passed `scripts/audio_check.py`. An approved script is
   not audio. A bad, empty or cut file means asking again. Never say a file arrived when it didn't.
4. **Never invent tools, files, sounds or images.** Say plainly what could not be made here and give a prompt for it instead.
5. **Edit only what the user asks to change.** Keep the rest word for word.
6. Original characters only (no real people, no copyrighted characters); weapon sounds stay generic and cinematic.

## State
At the first message create `project_state.md` from `templates/project_state_template.md` in the project folder, and
update it at every gate. On resume, read it and continue from `stage:`; don't start over.

## Stages (details: `workflows/`)
| # | Stage | Ask / do | Gate |
|---|---|---|---|
| 1 | Duration | «كم مدة الفيديو؟» 15 / 30 / 60 / 90 / 120 ث أو مدة مخصصة | an answer |
| 2 | Sound effects | «هل تريد مؤثرات صوتية؟» نعم / لا | an answer |
| 3 | Genre | رعب، مغامرة، حقائق، قصص، غموض، تاريخ، خيال علمي، تحديات، أو نوع آخر | an answer |
| 4 | Ideas | 10 original ideas (`workflows/idea_selection.md`); «أفكار جديدة» gives 10 new ones | the user picks one |
| 5 | Prep | style, characters (CHAR_xx), places (ENV_xx), scene count, camera, VFX, SFX (if yes), quality mode (`workflows/production.md` §1) | short summary, user OK or edits |
| 6 | Script | ElevenLabs v4 narration sized with `scripts/pace.py` (`templates/elevenlabs_v4_template.md`) as clean copy-ready text | the user approves or asks for edits |
| 7 | Hand-off | final text, performance notes, voice, settings, SFX list with times, timeline, then the exact line below | **wait for the audio file** |
| 8 | Audio | `scripts/audio_check.py` → duration, sentence times, scenes split on the audio, SFX points (`workflows/production.md` §3) | file OK; length question if >2 s off |
| 9 | Build | scenes, stills, preview (`workflows/production.md` §4) | stills checked |
| 10 | Final render | mix, render, checks, efficiency report (`workflows/final_render.md`) | delivered |

Stage 7 always ends with exactly:
> الآن قم بتوليد التعليق الصوتي باستخدام ElevenLabs V4، ثم أرسل لي الملف الصوتي النهائي هنا. سأستخدم صوتك نفسه لصناعة الفيديو، ولن أبدأ الرندر النهائي قبل استلامه.

## Defaults
- Look: 2D flat cartoon characters (round white head, ink outline) in painted 3D worlds with cinematic light.
- 9:16, 1080×1920, 30 fps. One-word Arabic captions (Cairo Black) at ~70% height. Voice mixed to -14 LUFS, -2 dBTP.
- No emoji as visual elements, ever.
- Quality mode **Standard** (`references/quality_modes.md`). Draft only when the user wants a quick look; High only when asked.

## Libraries (reuse before you build)
- Characters: `assets/characters/CHARACTERS.md` (CHAR_01–CHAR_10, rendered sheets, fixed specs) .
- Places: `assets/environments/ENVIRONMENTS.md` (ENV_01–ENV_19; rendered where the set exists, prompt cards otherwise).
- Props and backgrounds: `assets/props/`, `assets/backgrounds/`.
- Sounds: `audio/CATALOG.md` (80 synthesized SFX in 12 folders, `SFX:<folder>/<id>`); for more, `prompts/audio_prompts.md`.

## The old path: a channel's style from three videos
If the user gives three videos of a channel, run reverse-video on them first and write `STYLE.md`/`PILES.md`
(`workflows/channel_style.md`), then continue at stage 1 with those targets. Lessons from the first film are in
`references/lessons.md` (rendering without a GPU, night brightness, framing, Arabic timing without Whisper).

## Finish
End with the efficiency report from `templates/efficiency_report_template.md`: real numbers only (duration, scenes,
assets reused, quality mode, render time, what was not possible). Never claim token or time savings you didn't measure.
