"""Check the user's voice-over file and time its sentences, before any scene is locked to it.

  python3 scripts/audio_check.py voice.mp3 --script narration.txt --target 60 [--out audio_report.md]

Prints and writes: is the file a real, readable audio file (else ask the user again); its length against the target;
loudness; where the speech is (ffmpeg silencedetect, -35 dB / 0.18 s); each sentence of the script pinned to the speech
in order and spread by letters (close, not exact: no speech recognition runs here); and the pace in words a minute.
It never changes the audio. Needs ffmpeg and ffprobe only.
"""
import argparse, json, re, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument("audio")
ap.add_argument("--script")
ap.add_argument("--target", type=float)
ap.add_argument("--out", default="audio_report.md")
a = ap.parse_args()

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

pr = run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,codec_name,sample_rate,channels",
          "-of", "json", a.audio])
info = json.loads(pr.stdout or "{}")
streams = [s for s in info.get("streams", []) if s.get("codec_type") == "audio"]
if pr.returncode or not streams:
    sys.exit(f"NOT A READABLE AUDIO FILE: {a.audio}. Ask the user to send the ElevenLabs file again (mp3 or wav).")
dur = float(info["format"]["duration"])
lufs = run(["ffmpeg", "-hide_banner", "-i", a.audio, "-af", "loudnorm=print_format=json", "-f", "null", "-"]).stderr
m = re.search(r'"input_i"\s*:\s*"([-\d.inf]+)"', lufs); I = m.group(1) if m else "?"
m = re.search(r'"input_tp"\s*:\s*"([-\d.inf]+)"', lufs); TP = m.group(1) if m else "?"
sd = run(["ffmpeg", "-hide_banner", "-i", a.audio, "-af", "silencedetect=n=-35dB:d=0.18", "-f", "null", "-"]).stderr
starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", sd)]
ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", sd)]
# speech = the gaps between silences
speech, cur = [], 0.0
for i, s in enumerate(starts):
    if s - cur > 0.05: speech.append([cur, s])
    cur = ends[i] if i < len(ends) else dur
if dur - cur > 0.05: speech.append([cur, dur])
talk = sum(b - a_ for a_, b in speech)
problems = []
if dur < 2 or talk < 1: problems.append("almost no speech found: the file may be empty, cut, or the wrong file")
if speech and dur - speech[-1][1] < 0.03: problems.append("the speech runs to the very last frame: the take may be cut off")
if I not in ("?", "-inf") and float(I) < -35: problems.append(f"very quiet ({I} LUFS): check it is the final take")

L = [f"# Audio report: {a.audio}", "", f"- Length: **{dur:.2f} s**" + (f" (target {a.target:.0f} s, {dur - a.target:+.1f} s)" if a.target else ""),
     f"- Speech: {talk:.1f} s in {len(speech)} stretches; first word at {speech[0][0]:.2f} s, last ends {speech[-1][1]:.2f} s" if speech else "- Speech: none found",
     f"- Loudness as received: {I} LUFS integrated, true peak {TP} dBTP (the mix brings it to -14 LUFS / -2 dBTP)"]
if a.target:
    off = dur - a.target
    if abs(off) <= 2: L.append("- Fits the target: lock the film to this take as it is.")
    else: L.append(f"- **{abs(off):.1f} s {'long' if off > 0 else 'short'}**: ask the user: run the film to the take's length (recommended), "
                   f"or a gentle tempo change (no more than ±6%, atempo), or a new take. Never cut words.")
for p in problems: L.append(f"- **Problem:** {p}. Ask the user to check the file before going on.")

if a.script and speech:
    raw = open(a.script, encoding="utf-8").read()
    raw = re.sub(r"\[[^\]]*\]", " ", raw)
    sents = [s.strip() for s in re.split(r"(?<=[.!?؟…])\s+|\n+", raw) if re.search(r"[؀-ۿ\w]", s)]
    letters = [len(re.sub(r"[^؀-ۿ\w]", "", s)) for s in sents]
    nw = sum(len(s.split()) for s in sents)
    L += ["", f"- Pace: {nw} words, {nw * 60 / dur:.0f} words a minute over the whole take ({nw * 60 / talk:.0f} while speaking)", "",
          "## Sentences (pinned in order, spread by letters inside the speech: close, not exact)", "", "| # | Start | End | Sentence |", "|---|---|---|---|"]
    # lay the sentences over the speech timeline by letter share
    total = sum(letters); tl = []
    for s0, s1 in speech: tl.append((s0, s1))
    def at(frac):  # position along the speech-only timeline -> seconds
        target = frac * talk
        for s0, s1 in tl:
            if target <= s1 - s0: return s0 + target
            target -= s1 - s0
        return tl[-1][1]
    acc = 0
    for i, (s, n) in enumerate(zip(sents, letters), 1):
        t0, t1 = at(acc / total), at((acc + n) / total); acc += n
        L.append(f"| {i} | {t0:.2f} | {t1:.2f} | {s} |")
L += ["", "## Speech stretches", "", "| Start | End |", "|---|---|"] + [f"| {s:.2f} | {e:.2f} |" for s, e in speech]
open(a.out, "w", encoding="utf-8").write("\n".join(L) + "\n")
print("\n".join(L[:8 + len(problems)]))
print(f"... full report: {a.out}")
