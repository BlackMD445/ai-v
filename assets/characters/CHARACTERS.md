# Character library (CHAR_xx)

All ten are original, drawn in the kit's own engine by `kit/films/refs` (5 poses each, rendered here as stills).
Same flat 2D billboard style: round white head, ink outline, stick limbs, coloured vest. Specs are fixed: copy the spec line
from `kit/films/refs/film.ts` (`CHARS`) into a film unchanged, so the character looks the same in every video.

Expressions the engine has: neutral, smug, determined, angry, laugh, shock, worried, blow, smirk, sleepy.
Poses (arms): down, hips, point, up, lantern, cross, hammer, blow, belly, flail, coin, shrug, grope, fan, cough, raise, hang, match, knock; plus `walk`, `turn`, `look`.

Consistency notes for every character: never change colours, hat, height or seed mid-film; keep screen direction across
cuts; one character per colour family in a scene; for night scenes raise the grade rather than recolouring the vest.

## CHAR_01: سامي (البطل / Hero)

![CHAR_01](CHAR_01/sheet.jpg)

- **Look (fixed):** teal vest #2f7f74, cream shirt #f3efe6, red cap #d24a3a, dark-brown hair #3a2a22, height 1.55
- **Use:** Brave, curious; the default lead for adventure and challenges.
- **Reference images:** `CHAR_01/front_neutral.jpg`, `three_quarter_smirk.jpg`, `shock.jpg`, `determined_point.jpg`, `worried_walk.jpg`, `sheet.jpg`
- **Image-AI prompt (outside this kit):** see `prompts/image_prompts.md` → CHAR_01

## CHAR_02: نور (المساعدة / Helper)

![CHAR_02](CHAR_02/sheet.jpg)

- **Look (fixed):** orange vest #e08a2e, light shirt #fff4e0, no hat, brown hair #5a3424, pink blush, height 1.45
- **Use:** Cheerful sidekick; reacts big, explains facts.
- **Reference images:** `CHAR_02/front_neutral.jpg`, `three_quarter_smirk.jpg`, `shock.jpg`, `determined_point.jpg`, `worried_walk.jpg`, `sheet.jpg`
- **Image-AI prompt (outside this kit):** see `prompts/image_prompts.md` → CHAR_02

## CHAR_03: الغريب (الغامض / Mysterious)

![CHAR_03](CHAR_03/sheet.jpg)

- **Look (fixed):** near-black vest #2a2a3a, grey shirt #5a5a6e, black top hat #1a1a24 with red band, grey hair #8a8a96, tall 1.75
- **Use:** Never explains himself; good in mystery and history.
- **Reference images:** `CHAR_03/front_neutral.jpg`, `three_quarter_smirk.jpg`, `shock.jpg`, `determined_point.jpg`, `worried_walk.jpg`, `sheet.jpg`
- **Image-AI prompt (outside this kit):** see `prompts/image_prompts.md` → CHAR_03

## CHAR_04: القرين (شخصية الرعب / Horror (the double))

![CHAR_04](CHAR_04/sheet.jpg)

- **Look (fixed):** black body #1b1b21, dark shirt #2a2a32, no hat, hair = skin #fbf9f4 (no tuft), no blush, height 1.6, seed 7
- **Use:** From «الساعة التي تعدّ إلى الخلف». Two copies with the same spec and seed make a hero and his double.
- **Reference images:** `CHAR_04/front_neutral.jpg`, `three_quarter_smirk.jpg`, `shock.jpg`, `determined_point.jpg`, `worried_walk.jpg`, `sheet.jpg`
- **Image-AI prompt (outside this kit):** see `prompts/image_prompts.md` → CHAR_04

## CHAR_05: رحّال (المغامر / Adventurer)

![CHAR_05](CHAR_05/sheet.jpg)

- **Look (fixed):** khaki vest #8a7a4a, sand shirt #efe4c8, green beanie #4a6a3a, ginger-brown hair #7a4a2a, height 1.6
- **Use:** Explorer for deserts, caves, mountains, islands.
- **Reference images:** `CHAR_05/front_neutral.jpg`, `three_quarter_smirk.jpg`, `shock.jpg`, `determined_point.jpg`, `worried_walk.jpg`, `sheet.jpg`
- **Image-AI prompt (outside this kit):** see `prompts/image_prompts.md` → CHAR_05

## CHAR_06: زيد (طفل / Kid (boy))

![CHAR_06](CHAR_06/sheet.jpg)

- **Look (fixed):** blue vest #3a7ad0, white shirt, yellow striped cap #f2c23c/#ffffff, dark hair #2a1a14, blush, short 1.12
- **Use:** Kids' stories, school challenges.
- **Reference images:** `CHAR_06/front_neutral.jpg`, `three_quarter_smirk.jpg`, `shock.jpg`, `determined_point.jpg`, `worried_walk.jpg`, `sheet.jpg`
- **Image-AI prompt (outside this kit):** see `prompts/image_prompts.md` → CHAR_06

## CHAR_07: الحكيم (شخصية خيالية / Fantasy (the sage))

![CHAR_07](CHAR_07/sheet.jpg)

- **Look (fixed):** purple vest #5a3a8a, lilac shirt #e8dcf6, purple top hat #3a2466, white hair #e8e8f0, mustache, height 1.6
- **Use:** Wizard/sage for fantasy worlds and palaces.
- **Reference images:** `CHAR_07/front_neutral.jpg`, `three_quarter_smirk.jpg`, `shock.jpg`, `determined_point.jpg`, `worried_walk.jpg`, `sheet.jpg`
- **Image-AI prompt (outside this kit):** see `prompts/image_prompts.md` → CHAR_07

## CHAR_08: التاجر (شخصية تاريخية أصلية / Original historical (the merchant))

![CHAR_08](CHAR_08/sheet.jpg)

- **Look (fixed):** rust vest #7a3a2a with waistcoat buttons, cream shirt #f0e6d2, brown flat cap #4a3a2a, mustache, belly 0.6, height 1.55
- **Use:** An invented old-town merchant, not a real person; history and old-market stories.
- **Reference images:** `CHAR_08/front_neutral.jpg`, `three_quarter_smirk.jpg`, `shock.jpg`, `determined_point.jpg`, `worried_walk.jpg`, `sheet.jpg`
- **Image-AI prompt (outside this kit):** see `prompts/image_prompts.md` → CHAR_08

## CHAR_09: ليلى (طفلة / Kid (girl))

![CHAR_09](CHAR_09/sheet.jpg)

- **Look (fixed):** pink vest #c84a7a, light shirt #fff0f4, no hat, brown hair #3a2218, blush, short 1.15
- **Use:** Kids' stories; the curious one who asks the question.
- **Reference images:** `CHAR_09/front_neutral.jpg`, `three_quarter_smirk.jpg`, `shock.jpg`, `determined_point.jpg`, `worried_walk.jpg`, `sheet.jpg`
- **Image-AI prompt (outside this kit):** see `prompts/image_prompts.md` → CHAR_09

## CHAR_10: الحارس (الخصم / Villain (the guard))

![CHAR_10](CHAR_10/sheet.jpg)

- **Look (fixed):** dark-red vest #8a1e22, near-black shirt #2a1416, dark beanie #24181a, black hair, tall 1.8, belly 0.3
- **Use:** Antagonist, castle guard, chase pursuer.
- **Reference images:** `CHAR_10/front_neutral.jpg`, `three_quarter_smirk.jpg`, `shock.jpg`, `determined_point.jpg`, `worried_walk.jpg`, `sheet.jpg`
- **Image-AI prompt (outside this kit):** see `prompts/image_prompts.md` → CHAR_10
