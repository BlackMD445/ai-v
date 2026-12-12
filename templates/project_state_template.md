# project_state.md
<!-- Update at every gate. On resume, read this first and continue from `stage`. Never re-ask a filled field. -->

stage: 1-duration            # 1-duration | 2-sfx | 3-genre | 4-ideas | 5-prep | 6-script | 7-waiting-audio | 8-audio | 9-build | 10-render | done
language: ar (Fusha)
duration_s:                  # 15 | 30 | 60 | 90 | 120 | custom
sfx: ?                       # yes | no
genre:
ideas_shown: []              # titles already offered (no repeats on "أفكار جديدة")
idea:                        # the chosen title + one line
quality: Standard            # Draft | Standard | High (references/quality_modes.md)

## Voice
script_file: narration.txt
script_approved: no
voice: ""                    # the user's choice in ElevenLabs
settings: "model Eleven v4, stability ?, similarity ?, style ?, speed ?"
audio_received: no           # no | yes (<file>, <seconds>)  -- NO FINAL RENDER UNTIL yes

## Cast and places (fixed IDs)
characters: []               # e.g. CHAR_01 (hero), CHAR_04 (double)
places: []                   # e.g. ENV_04_old_house
props: []

## Progress
scenes_total:
scenes_done: []
remaining: []
render_log: []               # what was rendered, how long it took
notes: []                    # limits met, decisions the user made
