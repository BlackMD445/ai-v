# ai-v: Arabic animated Shorts, from the first question to the final render

`/ai-v` runs an Arabic conversation that ends with a 9:16 video built on **your own ElevenLabs v4 voice-over**:
duration → sound effects yes/no → genre → 10 ideas → prep → script → you generate the audio → video.
It never renders the final video before your audio file arrives.

## Install
- Claude Code: unzip so the folder is `~/.claude/skills/ai-v/` (SKILL.md at its top). Restart Claude Code.
- Claude apps: upload `ai-v.skill` (or the zip) as a skill where your organization allows it.
- It needs the **style-short** and **reverse-video** skills (github.com/kelano86/style-short, github.com/kelano86/reverse-video),
  Node 18+, ffmpeg, Python 3 (numpy + scipy only to rebuild the sound library).
- Optional: copy `kit/films/refs/` into the style-short kit's `src/films/` and register it in `films/index.ts` to
  re-render the character sheets (`node scripts/stills.mjs <frames> --id Refs --nocaps`).

## What's inside
| Folder | Contents |
|---|---|
| `SKILL.md` | the short controller: stages, gates, hard rules |
| `workflows/` | idea selection, production (prep → audio → build), final render, channel-style path |
| `templates/` | project_state, ElevenLabs v4 narration, hand-off message, scenes, storyboard, efficiency report |
| `prompts/` | image prompts (characters, places), camera/shot prompts, ElevenLabs sound prompts |
| `audio/` | **80 real sound effects** in 12 folders (horror, impacts, weapons, footsteps, nature, atmosphere, whooshes, transitions, scifi, cinematic, ui, ambience) + `CATALOG.md` |
| `assets/characters/` | **10 original characters** (CHAR_01–10), 5 rendered poses + a sheet each, `CHARACTERS.md` |
| `assets/environments/` | **19 places** (ENV_01–19): 5 built with rendered images, 14 as cards with light, colours, mood, camera and prompts |
| `assets/props/`, `assets/backgrounds/` | rendered props (clock, newspaper) and the studio background |
| `scripts/` | `pace.py` (word budget), `audio_check.py` (audio gate + sentence timing), `words_ar.py` (word timing without Whisper), `mix_sfx.py` (voice + SFX at their times, -14 LUFS), `sfx_synth.py` (rebuilds the sound library), `validate_package.py` |
| `examples/` | the real 60 s horror film run, and a 30 s facts dry run |
| `references/` | quality modes, lessons from the first film |
| `kit/films/refs/` | the kit film that draws the character sheets |

## Honest limits
- **Sounds** are synthesized by code (`scripts/sfx_synth.py`): original and free to use, but stylised. Animals,
  voices and realistic foley are approximations; `prompts/audio_prompts.md` has ElevenLabs prompts for realistic ones
  and for 13 sounds the library does not have. No file is empty or a placeholder.
- **Images** are rendered by the style-short engine here. Places without a built set have no image, only a card and a
  prompt. Nothing is downloaded or copied from elsewhere.
- No image or video AI model runs in this workspace; no speech recognition either (word timing is close, not exact).
- The ElevenLabs tag list changes between versions; the template names the tags the user's own takes used.
