# Example 2: facts, 30 s (a dry run of the conversation, stopped at the audio gate)

A rehearsal of stages 1–7 to test the flow. **No audio file was given, so nothing was rendered**: that is the gate
working, not a missing step.

## The conversation (Arabic, one question per message)
> **Claude:** كم تريد مدة الفيديو؟ 15 ثانية، 30، 60، 90، 120، أو اكتب مدة أخرى.
> **User:** 30
> **Claude:** هل تريد إضافة مؤثرات صوتية (SFX) للفيديو؟ نعم / لا
> **User:** نعم
> **Claude:** ما نوع المحتوى؟ رعب، مغامرة، حقائق، قصص، غموض، تاريخ، خيال علمي، تحديات، أو نوع آخر.
> **User:** حقائق

`project_state.md` now: `duration_s: 30`, `sfx: yes`, `genre: facts`, `stage: 4-ideas`.

## Stage 4: ten ideas (titles + hooks shown; each also gets a two-line description)
1. **ثلاثة قلوب ودم أزرق**: أول 3 ثوانٍ: «هل تعلم أن الأخطبوط يملك ثلاثة قلوب؟» على لقطة قريبة لقلب ينبض ثلاث مرات.
2. **العسل الذي لا يفسد**: جرة عسل تُفتح بعد قرون.
3. **البرق أسخن من الشمس**: صاعقة تضرب والشاشة تبيضّ.
4. **شجرة واحدة تمشي؟**: جذور تتحرك ببطء (fact to verify before use).
5. **لماذا لا ينام الدلفين؟**: نصف عين مفتوحة.
6. **أطول يوم على كوكب الزهرة**: شمس لا تتحرك.
7. **الرمل الذي يغني**: كثبان تصدر صوتاً.
8. **نملة تحمل خمسين ضعف وزنها**: نملة ترفع صندوقاً.
9. **القمر يبتعد كل سنة**: مسطرة بين الأرض والقمر.
10. **الماء الذي يغلي ويتجمد معاً**: النقطة الثلاثية.
> «اختر رقم الفكرة، أو اكتب "أفكار جديدة" لعشر أفكار أخرى.» → **User:** 1

## Stage 5: prep (summary sent)
- Characters: CHAR_02 نور (the explainer) + CHAR_06 زيد (asks the question). Places: no underwater set in the library →
  the explainer shots use the studio background (`assets/backgrounds/studio_plain.jpg`), and a new ENV_20 underwater
  set is marked "build" (one round, plus a prompt card).
- 10 shots (~1 cut / 3 s). Cameras: snap zoom on the hook, orbit around the octopus, top-down on the sea floor.
- SFX (yes): `ui/pop` on each fact, `whooshes/whoosh_fast` on scene changes, `ui/success_chime` on the last line,
  `atmosphere/ocean_waves` bed. Quality: Standard.

## Stage 6: the script
Word budget: `pace.py --duration 30 --genre facts` → 68–78 words. First draft had 47 words (18.5–21.2 s): **too
short, caught by the check**, extended. Final: `examples/facts_30s_narration.txt`, 75 words → 29.4–33.7 s.
Facts checked: three hearts; copper-based blood (haemocyanin) looks blue; the systemic heart stops while swimming;
about two-thirds of its neurons are in the arms; a severed arm still reacts.

## Stage 7: hand-off (abridged)
Voice: a bright, curious young voice (male or female). Settings: Eleven v4, stability 0.5, similarity 0.75,
style 0.25, speed 1.0. SFX list with approximate times; timeline: hook 0–3 s, hearts 3–9, blue blood 9–16,
swimming 16–23, arms 23–30. Then, verbatim:
> الآن قم بتوليد التعليق الصوتي باستخدام ElevenLabs V4، ثم أرسل لي الملف الصوتي النهائي هنا. سأستخدم صوتك نفسه لصناعة الفيديو، ولن أبدأ الرندر النهائي قبل استلامه.

`project_state.md`: `stage: 7-waiting-audio`, `audio_received: no`. **Stop.**

## Gate tests run on the scripts
- An empty file sent as "the audio": `audio_check.py` → `NOT A READABLE AUDIO FILE ... Ask the user to send the ElevenLabs file again` (exit 1).
- The real horror take: accepted, +6.8 s flagged with the three choices.
