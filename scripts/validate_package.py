"""Check the /ai-v package is complete and honest: every file the docs point to exists, every audio file is real,
non-silent audio, every image opens, and the catalogs match the folders.

  python3 scripts/validate_package.py [package_dir]
"""
import json, os, re, subprocess, sys
R = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..")
bad = []
need = ["SKILL.md", "README.md", "audio/CATALOG.md", "assets/characters/CHARACTERS.md", "assets/environments/ENVIRONMENTS.md",
        "assets/props/PROPS.md", "prompts/image_prompts.md", "prompts/video_prompts.md", "prompts/audio_prompts.md",
        "templates/narration_template.md", "templates/scene_template.md", "templates/storyboard_template.md",
        "templates/elevenlabs_v4_template.md", "templates/project_state_template.md", "templates/efficiency_report_template.md",
        "workflows/idea_selection.md", "workflows/production.md", "workflows/final_render.md", "workflows/channel_style.md",
        "examples/horror_video_example.md", "examples/facts_30s_example.md", "references/quality_modes.md", "references/lessons.md",
        "scripts/sfx_synth.py", "scripts/audio_check.py", "scripts/pace.py", "scripts/words_ar.py", "scripts/mix_sfx.py", "kit/films/refs/film.ts"]
for n in need:
    if not os.path.isfile(os.path.join(R, n)): bad.append(f"missing {n}")
skill = open(os.path.join(R, "SKILL.md"), encoding="utf-8").read()
if not skill.startswith("---\nname: ai-v\n"): bad.append("SKILL.md frontmatter name")
if "ولن أبدأ الرندر النهائي قبل استلامه" not in skill: bad.append("SKILL.md lacks the exact stage-7 line")
# every path mentioned in backticks in the docs exists
for root, _, files in os.walk(R):
    for f in files:
        if not f.endswith(".md"): continue
        for ref in re.findall(r"`((?:workflows|templates|prompts|references|examples|scripts|assets|audio|kit)/[^`\s]+\.(?:md|py|jpg|ts|txt))`", open(os.path.join(root, f), encoding="utf-8").read()):
            if not os.path.exists(os.path.join(R, ref)): bad.append(f"{f} points to missing {ref}")
# audio: catalog == files, each real and not silent
cat = open(os.path.join(R, "audio/CATALOG.md"), encoding="utf-8").read()
ids = set(re.findall(r"\| `([a-z]+/[a-z0-9_]+)` \|", cat))
files = {os.path.relpath(os.path.join(r, f), os.path.join(R, "audio"))[:-4] for r, _, fs in os.walk(os.path.join(R, "audio")) for f in fs if f.endswith(".mp3")}
for x in ids - files: bad.append(f"catalog lists {x} but no file")
for x in files - ids: bad.append(f"file {x} not in catalog")
for x in sorted(files):
    p = os.path.join(R, "audio", x + ".mp3")
    o = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.search(r"mean_volume: ([-\d.]+)", o)
    if not m or float(m.group(1)) < -45: bad.append(f"audio {x} unreadable or silent")
# images open
imgs = [os.path.join(r, f) for r, _, fs in os.walk(os.path.join(R, "assets")) for f in fs if f.endswith((".jpg", ".png"))]
for p in imgs:
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=width", "-of", "csv=p=0", p], capture_output=True, text=True)
    if o.returncode or not o.stdout.strip(): bad.append(f"image {p} does not open")
for c in range(1, 11):
    d = os.path.join(R, f"assets/characters/CHAR_{c:02d}")
    if len([f for f in os.listdir(d) if f.endswith(".jpg")]) != 6: bad.append(f"CHAR_{c:02d} should have 5 poses + sheet")
print(f"{len(files)} sounds, {len(imgs)} images checked")
print("OK" if not bad else "PROBLEMS:\n- " + "\n- ".join(bad))
sys.exit(1 if bad else 0)
