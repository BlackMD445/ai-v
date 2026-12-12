# Camera and shot prompts

Inside the kit a camera move is code (`cam: (t) => ({ pos, tgt, fov })`). These lines are what to write in
`SCENES.md`, and the same wording works as a prompt for an outside video AI if the user has one.

| Move | Meaning | Kit recipe (t = 0..1 over the shot) | Prompt wording |
|---|---|---|---|
| Dolly in | dread, focus | pos moves toward tgt, ease in-out | "slow dolly in toward ..." |
| Dolly out | reveal, isolation | pos moves away from tgt | "slow dolly out revealing ..." |
| Tracking | follow action | pos and tgt move with the character, same offset | "tracking shot beside ... walking" |
| Pan | survey | tgt swings, pos fixed | "slow pan left across ..." |
| Tilt | scale, look up/down | tgt moves vertically | "tilt up from ... to ..." |
| Orbit | importance, reveal | pos circles tgt (angle = t·90°) | "orbit around ..." |
| Crane | establish, end | pos rises/falls, tgt fixed | "crane up over ..." |
| Top-down | map, fall, pattern | pos straight above tgt, fov 40 | "top-down view of ..." |
| Handheld | fear, urgency | small noise on pos and tgt (`shakeAt`) | "handheld, slight shake" |
| Snap zoom | shock | fov drops 50→25 in 4 frames | "snap zoom on ..." |
| Whip pan | transition | tgt swings fast with motion blur | "whip pan to ..." |

Shot prompt pattern: `[shot size], [subject CHAR_xx doing ...], [place ENV_xx], [move], [light], [mood], vertical 9:16, 2D cartoon characters in a 3D world, no text`.
