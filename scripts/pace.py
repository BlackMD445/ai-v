"""How many Arabic words fit a duration, and how long a script will run.

  python3 scripts/pace.py --duration 60 --genre horror          # word budget for 60 s
  python3 scripts/pace.py --script narration.txt --genre facts  # estimated length of a script

ElevenLabs tags ([whispers], [pause] ...) and [00:00-00:03 | ...] headers are not counted as words; each [pause]
or "..." adds its pause. Rates are words per minute of a finished take, pauses included.
Only "horror" is measured (the clock film: 116 words in a 66.8 s take with long dramatic pauses = 104 wpm);
the others are starting estimates. Correct the WPM table below as real takes come in.
"""
import argparse, re

WPM = {  # (low, high) words a minute, Fusha, ElevenLabs v4
    "horror": (100, 115), "mystery": (105, 120), "stories": (115, 135), "history": (115, 135),
    "adventure": (125, 145), "scifi": (120, 140), "facts": (135, 155), "challenges": (135, 155), "other": (115, 140),
}
PAUSE = {"[pause]": 0.6, "[long pause]": 1.2, "...": 0.35, "…": 0.35}

def words_of(text):
    text = re.sub(r"\[\d[^\]]*\]", " ", text)  # section headers
    text = re.sub(r"\[[^\]]*\]", " ", text)  # tags
    return [w for w in re.split(r"\s+", text) if re.search(r"[؀-ۿA-Za-z0-9]", w)]

def pauses_of(text):
    t = text.lower(); return sum(t.count(k) * v for k, v in PAUSE.items())

ap = argparse.ArgumentParser()
ap.add_argument("--genre", default="other", choices=sorted(WPM))
ap.add_argument("--duration", type=float)
ap.add_argument("--script")
a = ap.parse_args()
lo, hi = WPM[a.genre]
if a.duration:
    print(f"{a.duration:.0f} s of {a.genre}: {round(a.duration * lo / 60)}-{round(a.duration * hi / 60)} words "
          f"(aim for the middle, {round(a.duration * (lo + hi) / 120)}; leave ~0.5 s of air at the end)")
if a.script:
    raw = open(a.script, encoding="utf-8").read()
    n = len(words_of(raw)); p = pauses_of(raw)
    print(f"{n} words, about {p:.1f} s of written pauses: "
          f"{n * 60 / hi + p * 0.5:.1f}-{n * 60 / lo + p * 0.5:.1f} s at {a.genre} pace")
