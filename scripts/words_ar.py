"""Time every word of an Arabic narration without Whisper (blocked in this workspace).

ffmpeg's silencedetect finds where the voice speaks; the script's words (ElevenLabs tags and section headers removed)
are laid over the speech in order, each taking time in proportion to its letters, never across a silence.
Close, not exact: check the captions against the voice, and nudge with --pad.

  $PY -I scripts/words_ar.py --film clock public/clock/voice.wav src/films/clock/script.txt
"""
import argparse, json, re, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument("--film", required=True)
ap.add_argument("audio")
ap.add_argument("script")
ap.add_argument("--noise", default="-35dB")
ap.add_argument("--min-silence", type=float, default=0.18)
a = ap.parse_args()

def clean(text):
    text = re.sub(r"\[[^\]]*\]", " ", text)  # [tags] and [00:00-00:03 | ...] headers
    text = text.replace("«", " ").replace("»", " ")
    return text

words = []
for tok in clean(open(a.script, encoding="utf-8").read()).split():
    m = re.match(r"^(.*?)([.,!?؟،…:;]*)$", tok)
    w, p = m.group(1), m.group(2)
    if not w:
        if words: words[-1]["p"] += p
        continue
    words.append({"w": w, "p": p})

dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.audio], capture_output=True, text=True).stdout)
log = subprocess.run(["ffmpeg", "-i", a.audio, "-af", f"silencedetect=noise={a.noise}:d={a.min_silence}", "-f", "null", "-"], capture_output=True, text=True).stderr
starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
speech, cur = [], 0.0
for s0, e0 in zip(starts, ends + [dur] * (len(starts) - len(ends))):
    if s0 > cur + 0.05: speech.append([cur, s0])
    cur = e0
if cur < dur - 0.05: speech.append([cur, dur])
total = sum(e - s for s, e in speech)
weights = [len(w["w"]) + 1.5 for w in words]
W = sum(weights)
# lay the words over the speech time in order
out, acc, si = [], 0.0, 0
def at(x):  # speech-time x -> clock time
    for s, e in speech:
        if x <= e - s + 1e-9: return s + x
        x -= e - s
    return speech[-1][1]
for w, k in zip(words, weights):
    d = total * k / W
    s, e = at(acc + 1e-6), at(acc + d)
    # never across a silence: end at the end of the stretch it started in
    for s1, e1 in speech:
        if s1 <= s <= e1: e = min(e, e1); break
    out.append({"w": w["w"], "s": round(s, 3), "e": round(e, 3), "p": w["p"]})
    acc += d
json.dump(out, open(f"src/films/{a.film}/words.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(f"{len(out)} words over {len(speech)} stretches of speech ({total:.1f} s of {dur:.1f} s)")
