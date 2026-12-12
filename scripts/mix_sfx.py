"""Mix the user's voice with library sound effects at their times, then bring the mix to -14 LUFS / -2 dBTP.

  python3 scripts/mix_sfx.py voice.mp3 cues.txt mix.wav [--lib audio]

cues.txt, one cue a line (# comments allowed):   <seconds> <folder/id> [gain dB, default -10]
  0.10  horror/knock_wall_x3  -6
  0.00  horror/clock_hum_electric  -20
The output is exactly as long as the voice (effects past the end are cut). Needs ffmpeg only.
"""
import argparse, json, os, re, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument("voice"); ap.add_argument("cues"); ap.add_argument("out")
ap.add_argument("--lib", default=os.path.join(os.path.dirname(__file__), "..", "audio"))
a = ap.parse_args()

cues = []
for n, line in enumerate(open(a.cues, encoding="utf-8"), 1):
    line = line.split("#")[0].strip()
    if not line: continue
    p = line.split()
    f = os.path.join(a.lib, p[1] + ".mp3")
    if not os.path.isfile(f): sys.exit(f"line {n}: no sound {p[1]} in {a.lib} (see audio/CATALOG.md)")
    cues.append((float(p[0]), f, float(p[2]) if len(p) > 2 else -10.0))

inputs = ["-i", a.voice]; parts = []
for i, (t, f, g) in enumerate(cues, 1):
    inputs += ["-i", f]
    ms = int(t * 1000)
    parts.append(f"[{i}:a]aformat=sample_rates=44100:channel_layouts=stereo,volume={g}dB,adelay={ms}|{ms}[s{i}]")
mix = "[0:a]aformat=sample_rates=44100:channel_layouts=stereo[v];" + ";".join(parts) + (";" if parts else "")
mix += "[v]" + "".join(f"[s{i}]" for i in range(1, len(cues) + 1)) + f"amix=inputs={len(cues) + 1}:duration=first:normalize=0[m]"
tmp = a.out + ".pre.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", mix, "-map", "[m]", tmp], check=True)
# two-pass loudness
o = subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "loudnorm=I=-14:TP=-2:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
m = json.loads(o[o.rindex("{"):o.rindex("}") + 1])
af = (f"loudnorm=I=-14:TP=-2:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
      f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", af, "-ar", "44100", a.out], check=True)
os.remove(tmp)
o = subprocess.run(["ffmpeg", "-hide_banner", "-i", a.out, "-af", "loudnorm=print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
r = json.loads(o[o.rindex("{"):o.rindex("}") + 1])
print(f"{len(cues)} effects mixed -> {a.out}: {r['input_i']} LUFS, true peak {r['input_tp']} dBTP")
