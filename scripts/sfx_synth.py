"""Build the /ai-v sound-effects library from code: every file is synthesized here (noise, oscillators, filters,
envelopes, a small reverb). Nothing is sampled or downloaded, so every sound is original and free to use.
Writes audio/<folder>/<id>.mp3 (44.1 kHz mono) and audio/CATALOG.md from the same table.

  python3 scripts/sfx_synth.py [out_dir]        # needs numpy, scipy and ffmpeg
Synthesized sounds are clean and usable but stylised: for realism (animals, voices, real doors), use the
ElevenLabs prompts in prompts/audio_prompts.md.
"""
import os, subprocess, sys, tempfile
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
RNG = np.random.default_rng(7)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "audio")


# ------------------------------------------------------------------ building blocks
def t_(d): return np.arange(int(d * SR)) / SR
def noise(d): return RNG.standard_normal(int(d * SR))
def silence(d): return np.zeros(int(d * SR))
def lp(x, f, o=4): return sosfilt(butter(o, min(f, SR / 2 - 100), "low", fs=SR, output="sos"), x)
def hp(x, f, o=4): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, lo, hi, o=4): return sosfilt(butter(o, [lo, min(hi, SR / 2 - 100)], "band", fs=SR, output="sos"), x)
def env_exp(d, k): return np.exp(-t_(d) * k)
def adsr(d, a=0.01, r=0.2):
    n = int(d * SR); e = np.ones(n); na, nr = max(1, int(a * SR)), max(1, int(r * SR))
    e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e
def sweep(f0, f1, d, kind="sin"):
    f = np.geomspace(f0, f1, int(d * SR)); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) if kind == "sin" else 2 * ((ph / (2 * np.pi)) % 1) - 1
def tone(f, d, kind="sin", detune=0.0):
    tt = t_(d); ph = 2 * np.pi * f * (1 + detune) * tt
    return {"sin": np.sin(ph), "saw": 2 * ((ph / (2 * np.pi)) % 1) - 1, "sq": np.sign(np.sin(ph)), "tri": 2 * np.abs(2 * ((ph / (2 * np.pi)) % 1) - 1) - 1}[kind]
def place(base, x, at):
    i = max(0, int(at * SR)); j = min(len(base), i + len(x)); base[i:j] += x[: j - i]; return base
def reverb(x, size=1.2, wet=0.3):
    ir = noise(size) * env_exp(size, 6 / size); ir = lp(ir, 6000); ir /= np.abs(ir).sum() ** 0.5 * 3
    y = fftconvolve(np.concatenate([x, silence(size)]), ir)[: len(x) + int(size * SR)]
    return np.concatenate([x, silence(size)]) * (1 - wet) + y * wet
def norm(x, peak=0.89): m = np.abs(x).max(); return x / m * peak if m > 0 else x
def fade(x, a=0.005, r=0.05):
    n = len(x); na, nr = int(a * SR), int(r * SR); x = x.copy()
    if na: x[:na] *= np.linspace(0, 1, na)
    if nr: x[-nr:] *= np.linspace(1, 0, nr)
    return x

# ------------------------------------------------------------------ single hits
def knock(bright=1.0):
    d = 0.25; body = tone(110, d) * env_exp(d, 30) + tone(180, d) * env_exp(d, 45) * 0.6
    click = hp(noise(d), 1500 * bright) * env_exp(d, 120) * 0.5
    return lp(body + click, 3000 * bright)
def beat(f, d, gap, ln):
    x = silence(ln); place(x, thud(f, d), 0); place(x, thud(f - 5, d) * 0.7, gap); return x
def thud(f=60, d=0.5): return tone(f, d) * env_exp(d, 9) + lp(noise(d), 300) * env_exp(d, 25) * 0.6
def step(surface):
    d = 0.22
    if surface == "wood": x = lp(noise(d), 1800) * env_exp(d, 40) + tone(140, d) * env_exp(d, 35) * 0.5
    elif surface == "gravel": x = sum(place(silence(d), bp(noise(0.02), 1500, 6000) * env_exp(0.02, 150) * RNG.uniform(.3, 1), RNG.uniform(0, .12)) for _ in range(14))
    elif surface == "snow": x = bp(noise(d), 400, 3500) * env_exp(d, 18) * (1 + 0.6 * np.sign(np.sin(2 * np.pi * 90 * t_(d))))
    else: x = hp(noise(d), 300) * env_exp(d, 60) + tone(90, d) * env_exp(d, 40) * 0.4  # concrete
    return x
def steps(surface, n=8, gap=0.55, jitter=0.04):
    out = silence(n * gap + 0.4)
    for i in range(n): place(out, step(surface) * RNG.uniform(0.7, 1.0), i * gap + RNG.uniform(-jitter, jitter) + 0.05)
    return out
def whoosh(d=0.8, f0=300, f1=3000, peak=0.5):
    n = noise(d); tt = t_(d) / d; e = np.exp(-((tt - peak) ** 2) / 0.04)
    out = np.zeros_like(n); seg = 2048
    for i in range(0, len(n), seg):  # moving band-pass
        k = i / len(n); fc = f0 * (f1 / f0) ** (k if f1 > f0 else k)
        out[i:i + seg] = bp(n[i:i + seg + 0], max(60, fc * 0.6), fc * 1.6, 2)[: len(n[i:i + seg])]
    return lp(out, 8000) * e

# ------------------------------------------------------------------ the library: (folder, id, seconds, fn, description, use)
L = []
def S(folder, id_, desc, use):
    def deco(fn): L.append((folder, id_, fn, desc, use)); return fn
    return deco

# horror
@S("horror", "knock_wall_x3", "Three heavy knocks from inside a wall, muffled", "the hook of a haunted-house story; a loop's return")
def _(): x = silence(2.2); [place(x, lp(knock(0.6), 1200), a) for a in (0.05, 0.6, 1.15)]; return reverb(x, 0.6, 0.25)
@S("horror", "knock_door_x3", "Three sharp knocks on a wooden door", "someone at the door; a warning")
def _(): x = silence(2.0); [place(x, knock(1.0), a) for a in (0.05, 0.4, 0.75)]; return reverb(x, 0.8, 0.2)
@S("horror", "heartbeat_slow", "Slow heartbeat, chest-deep, 60 bpm", "dread building, a character frozen")
def _(): x = silence(6); [place(x, beat(55, .3, .22, .6), a) for a in np.arange(0.1, 5.8, 1.0)]; return lp(x, 400)
@S("horror", "heartbeat_fast", "Fast heartbeat, 120 bpm", "panic, running, the reveal")
def _(): x = silence(5); [place(x, beat(58, .2, .16, .4), a) for a in np.arange(0.05, 4.8, 0.5)]; return lp(x, 450)
@S("horror", "drone_low", "Low dark drone, slowly pulsing", "under any tense scene")
def _(): d = 10; x = sum(tone(f, d, "saw") for f in (41, 41.6, 82.3)) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.2 * t_(d))); return fade(lp(x, 220), 1.5, 2)
@S("horror", "drone_dissonant", "Dissonant high drone (close minor seconds)", "something is wrong; a long stare")
def _(): d = 10; x = sum(tone(f, d) * (1 + 0.004 * np.sin(2 * np.pi * r * t_(d))) for f, r in ((622, .3), (659, .23), (698, .17))); return fade(x, 2, 2)
@S("horror", "clock_tick", "Mechanical clock ticking, 1 per second", "waiting; time passing")
def _(): x = silence(6); [place(x, hp(noise(0.03), 2500) * env_exp(.03, 200) * (1 if i % 2 else .7), i + .05) for i in range(6)]; return reverb(x, .3, .15)
@S("horror", "clock_hum_electric", "Faint electrical hum of a digital clock (50 Hz + harmonics)", "a dark room with a glowing clock")
def _(): d = 8; x = sum(tone(50 * k, d) / k for k in (1, 2, 3, 5)) * 0.5 + hp(noise(d), 6000) * 0.02; return fade(x, 1, 1)
@S("horror", "bulb_buzz_flicker", "A failing bulb: buzz that cuts in and out", "a lone bulb, a basement")
def _():
    d = 6; x = sum(tone(100 * k, d, "saw") / k for k in (1, 2, 3)) * 0.4 + bp(noise(d), 2000, 5000) * 0.05
    gate = (np.repeat(RNG.random(int(d * 20)) > 0.15, SR // 20)[: len(x)]).astype(float); return fade(lp(x * np.pad(gate, (0, len(x) - len(gate))), 4000), .1, .3)
@S("horror", "breath_tense", "Tense, shaky breathing (in and out)", "a character hiding; close-up")
def _():
    x = silence(6)
    for a in np.arange(0.2, 5.5, 1.4): place(x, bp(noise(.6), 500, 2500) * np.sin(np.linspace(0, np.pi, int(.6 * SR))) ** 2 * .6, a); place(x, bp(noise(.7), 300, 1800) * np.sin(np.linspace(0, np.pi, int(.7 * SR))) ** 2 * .5, a + .65)
    return x
@S("horror", "whisper_texture", "Unintelligible whispering texture (shaped noise, no words)", "a voice from nowhere; ghosts")
def _():
    d = 5; n = bp(noise(d), 1800, 7000) * (np.abs(np.sin(2 * np.pi * 3.1 * t_(d))) ** 3) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.7 * t_(d)))
    return fade(reverb(n, 1.5, .5), .5, 1)
@S("horror", "stinger_jumpscare", "Jump-scare stinger: hit + screeching cluster", "the shock frame")
def _():
    d = 2.5; cl = sum(tone(f, d, "saw") for f in (880, 932, 988, 1046)) * env_exp(d, 2) * .25
    return reverb(cl + thud(45, d) * 1.2 + hp(noise(d), 3000) * env_exp(d, 8) * .4, 1.5, .35)
@S("horror", "reverse_swell", "Reverse swell rushing into a hit point at the end", "the second before a reveal")
def _(): x = reverb(hp(noise(.3), 800) * env_exp(.3, 10), 2.5, .9); x = x[::-1]; return fade(x, .05, .02)
@S("horror", "door_creak_slow", "Slow creaking hinge of an old door", "a door opening on darkness")
def _():
    d = 3; f = 180 + 120 * np.sin(np.linspace(0, 2.5, int(d * SR))) ** 2
    pulses = np.sin(2 * np.pi * np.cumsum(f) / SR) > 0.97
    x = bp(pulses.astype(float) * noise(d), 300, 2600) + tone(1, d) * 0
    return reverb(fade(x * adsr(d, .3, .6), .1, .3), .8, .3)
@S("horror", "silence_cut", "Loud hit, then dead silence (the cinematic cut-to-silence)", "lights out; the moment before a scare")
def _(): return np.concatenate([thud(40, 0.15) + hp(noise(.15), 1000) * env_exp(.15, 40), silence(2.0)])

# impacts
@S("impacts", "boom_sub", "Deep sub boom", "title hits, scene changes, reveals")
def _(): d = 3; return reverb(sweep(80, 30, d) * env_exp(d, 2.2) + lp(noise(d), 200) * env_exp(d, 6) * .5, 1.5, .25)
@S("impacts", "hit_cinematic", "Cinematic impact: low punch + bright crack + tail", "a beat landing on a word")
def _(): d = 2.5; return reverb(thud(50, d) * 1.2 + hp(noise(d), 2500) * env_exp(d, 30) * .7, 1.8, .35)
@S("impacts", "door_slam", "A heavy door slamming shut", "a door closing someone in")
def _(): d = 1.2; x = thud(70, d) + lp(noise(d), 1500) * env_exp(d, 20) * .8 + place(silence(d), hp(noise(.05), 2000) * env_exp(.05, 80) * .3, .02); return reverb(x, 1.0, .3)
@S("impacts", "body_fall", "A body or sack falling on a wooden floor", "a fall, a faint")
def _(): x = silence(1.2); place(x, thud(80, .5), .02); place(x, thud(95, .3) * .5, .18); place(x, lp(noise(.4), 900) * env_exp(.4, 12) * .4, .2); return x
@S("impacts", "crash_debris", "Crash with falling debris", "something breaking; a collapse")
def _():
    d = 3; x = thud(55, d) + hp(noise(d), 1000) * env_exp(d, 10) * .6
    for _ in range(30): place(x, bp(noise(.04), 1500, 7000) * env_exp(.04, 90) * RNG.uniform(.1, .5), RNG.uniform(.1, 2.2))
    return reverb(x, 1.2, .25)
@S("impacts", "punch_soft", "Soft cartoon punch / bump", "light comedy hits")
def _(): d = .4; return sweep(200, 70, d) * env_exp(d, 18) + lp(noise(d), 2000) * env_exp(d, 60) * .4
@S("impacts", "metal_clang", "Metal clang with ring", "a gate, a pipe, armor")
def _(): d = 2.5; x = sum(tone(f, d) * env_exp(d, k) for f, k in ((523, 3), (1187, 4), (1913, 5), (2777, 7))) + hp(noise(d), 3000) * env_exp(d, 60); return reverb(x, 1, .2)

# footsteps
for s in ("wood", "gravel", "snow", "concrete"):
    L.append(("footsteps", f"steps_{s}_walk", (lambda s=s: steps(s)), f"Eight walking footsteps on {s}", f"walking on {s}"))
L.append(("footsteps", "steps_concrete_run", lambda: steps("concrete", 12, 0.3, .02), "Running footsteps on concrete", "a chase"))
L.append(("footsteps", "steps_wood_creep", lambda: steps("wood", 5, 1.1, .1), "Slow creeping steps on old wood", "sneaking; someone upstairs"))

# atmosphere / nature / ambience
@S("atmosphere", "wind_gentle", "Gentle wind, slow gusts", "open landscapes, desert, a roof at night")
def _(): d = 12; g = 0.5 + 0.5 * np.sin(2 * np.pi * 0.11 * t_(d)) ** 2; return fade(bp(noise(d), 200, 1200) * g, 2, 2)
@S("atmosphere", "wind_storm", "Storm wind, howling gusts", "storm, mountain peak, a ship")
def _():
    d = 12; g = 0.4 + 0.6 * np.abs(np.sin(2 * np.pi * 0.17 * t_(d)))
    howl = sweep(300, 500, d) * (0.5 + 0.5 * np.sin(2 * np.pi * .23 * t_(d))) * .15
    return fade(bp(noise(d), 150, 2500) * g + howl, 2, 2)
@S("atmosphere", "rain_steady", "Steady rain", "night streets, windows, sadness")
def _():
    d = 12; x = hp(lp(noise(d), 9000), 800) * .3
    for _ in range(400): place(x, hp(noise(.01), 3000) * env_exp(.01, 400) * RNG.uniform(.1, .6), RNG.uniform(0, d - .02))
    return fade(x, 1.5, 1.5)
@S("atmosphere", "thunder_rumble", "Distant thunder rumble", "storm approaching")
def _(): d = 7; return fade(lp(noise(d), 160) * (env_exp(d, .6) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * .9 * t_(d))))) , .3, 2)
@S("atmosphere", "thunder_crack", "Close thunder crack then rumble", "lightning flash on cut")
def _(): d = 6; return reverb(hp(noise(d), 1500) * env_exp(d, 25) * .8 + lp(noise(d), 200) * env_exp(d, .9), 2, .3)
@S("atmosphere", "ocean_waves", "Waves on a shore, slow cycle", "island, beach, sea")
def _(): d = 14; w = np.sin(np.pi * ((t_(d) / 4.5) % 1)) ** 3; return fade(lp(noise(d), 2500) * w + lp(noise(d), 400) * .2, 2, 2)
@S("atmosphere", "river_stream", "Running stream / river water", "forest, village, travel")
def _(): d = 12; x = bp(noise(d), 600, 5000) * (0.6 + 0.4 * lp(np.abs(noise(d)), 8)); return fade(norm(x) * .6, 1.5, 1.5)
@S("atmosphere", "fire_crackle", "Campfire crackle", "camps, fireplaces, torches")
def _():
    d = 10; x = lp(noise(d), 500) * .15
    for _ in range(160): place(x, hp(noise(.008), 2000) * env_exp(.008, 500) * RNG.uniform(.2, 1), RNG.uniform(0, d - .01))
    return fade(x, 1, 1)
@S("atmosphere", "room_tone_night", "Quiet room at night (air, faint hum)", "under dialogue in interiors")
def _(): d = 12; return fade(lp(noise(d), 600) * .2 + tone(60, d) * .02, 1, 1)
@S("nature", "crickets_night", "Crickets chirping at night", "summer nights, village, forest")
def _():
    d = 10; x = silence(d)
    for _ in range(60):
        a = RNG.uniform(0, d - .5); f = RNG.uniform(4200, 5200)
        place(x, tone(f, .25) * (np.sin(2 * np.pi * 30 * t_(.25)) > 0) * adsr(.25, .01, .05) * RNG.uniform(.1, .3), a)
    return fade(x, 1, 1)
@S("nature", "birds_morning", "Morning birds (synthesized chirps)", "dawn, a village waking")
def _():
    d = 10; x = silence(d)
    for _ in range(40):
        a = RNG.uniform(0, d - .4); f0 = RNG.uniform(2500, 4500)
        place(x, sweep(f0, f0 * RNG.uniform(1.2, 1.8), .12) * adsr(.12, .01, .04) * RNG.uniform(.2, .5), a)
    return reverb(x, .8, .2)
@S("nature", "owl_hoot", "Owl hooting twice (stylised)", "a forest at night")
def _():
    x = silence(3)
    for a in (.1, .9): place(x, (tone(390, .5) + .3 * tone(780, .5)) * np.sin(np.linspace(0, np.pi, int(.5 * SR))) ** 2 * .6, a)
    return reverb(x, 1.5, .4)
@S("nature", "wolf_howl_distant", "Distant howl (stylised, rising then falling)", "mountains, wilderness, a full moon")
def _():
    d = 4; f = np.interp(t_(d), [0, .8, 2.5, 4], [350, 620, 600, 380]) * (1 + .01 * np.sin(2 * np.pi * 5 * t_(d)))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + .3 * np.sin(4 * np.pi * np.cumsum(f) / SR)
    return reverb(lp(x * adsr(d, .4, 1.2), 2500) * .6, 2.5, .5)
@S("ambience", "city_far", "Distant city: traffic wash and a far horn", "a modern city, rooftops")
def _(): d = 12; x = lp(noise(d), 700) * (0.7 + .3 * np.sin(2 * np.pi * .07 * t_(d))); place(x, (tone(370, .6, "saw") + tone(466, .6, "saw")) * adsr(.6) * .05, 6); return fade(x, 1.5, 1.5)
@S("ambience", "crowd_murmur", "Crowd murmur (indistinct, no words)", "markets, stations, a hall")
def _(): d = 10; x = sum(bp(noise(d), 300, 3000) * (np.abs(np.sin(2 * np.pi * RNG.uniform(1.5, 4) * t_(d) + RNG.uniform(0, 6)))) for _ in range(6)); return fade(norm(x) * .5, 1, 1)
@S("ambience", "station_chime", "Station announcement chime (three notes)", "train station, airport")
def _(): x = silence(2.5); [place(x, tone(f, 1.2) * env_exp(1.2, 3) * .5 + tone(2 * f, 1.2) * env_exp(1.2, 5) * .1, a) for f, a in ((659, .05), (523, .45), (392, .85))]; return reverb(x, 1.5, .35)
@S("ambience", "cave_drips", "Water dripping in a cave", "caves, tunnels, dungeons")
def _():
    x = silence(10)
    for _ in range(14): f = RNG.uniform(900, 1600); place(x, sweep(f * 1.4, f, .06) * env_exp(.06, 60) * RNG.uniform(.3, .8), RNG.uniform(0, 9.5))
    return reverb(x, 2.5, .55)
@S("ambience", "lab_machines", "Lab machines: hum, beeps, pump", "a lab, a control room")
def _():
    d = 10; x = tone(120, d) * .08 + tone(240, d) * .04 + lp(noise(d), 300) * .05 * (np.sin(2 * np.pi * .5 * t_(d)) > 0)
    for a in np.arange(.5, d, 1.7): place(x, tone(1800, .08) * .1, a)
    return fade(x, 1, 1)

# whooshes / transitions
L.append(("whooshes", "whoosh_fast", lambda: whoosh(0.5, 400, 4000, .45), "Fast whoosh past the camera", "fast camera moves, whip pans"))
L.append(("whooshes", "whoosh_slow", lambda: whoosh(1.6, 150, 1500, .55), "Slow heavy whoosh", "a big object passing; slow flights"))
L.append(("whooshes", "whoosh_double", lambda: whoosh(.45, 500, 4000, .5) + np.pad(whoosh(.45, 500, 4000, .5), (int(.3 * SR), 0))[: int(.45 * SR)] , "Two quick whooshes", "a spin; a double cut"))
L.append(("whooshes", "swish_short", lambda: whoosh(.25, 1500, 7000, .4), "Short thin swish", "text pops, quick gestures"))
L.append(("whooshes", "fly_by_camera", lambda: whoosh(2.2, 120, 2500, .5) * 1.0 + whoosh(2.2, 200, 3500, .52) * .5, "Camera fly-by (long doppler-like pass)", "a drone shot over a city or landscape"))
@S("transitions", "riser_short", "2 s tension riser into a cut", "before a reveal or cut")
def _(): d = 2; return fade(sweep(200, 1600, d, "saw") * .25 * (t_(d) / d) ** 2 + hp(noise(d), 2000) * (t_(d) / d) ** 3 * .4, .05, .02)
@S("transitions", "riser_long", "6 s riser, slowly climbing", "the build-up of a whole sequence")
def _(): d = 6; return fade(sum(sweep(f, f * 4, d, "saw") for f in (110, 111.5)) * .2 * (t_(d) / d) ** 2 + hp(noise(d), 1500) * (t_(d) / d) ** 4 * .5, .2, .02)
@S("transitions", "downer", "Falling 'power-down' downer", "after a reveal; failure")
def _(): d = 2.5; return fade(sweep(800, 50, d, "saw") * env_exp(d, 1.2) * .4, .01, .3)
@S("transitions", "glitch", "Digital glitch burst", "a digital cut; something malfunctions")
def _():
    x = silence(.8)
    for _ in range(14): a = RNG.uniform(0, .7); dd = RNG.uniform(.01, .06); place(x, tone(RNG.uniform(200, 3000), dd, "sq") * .3, a)
    return x
@S("transitions", "tape_stop", "Tape-stop slow-down", "a joke landing; time freezing")
def _(): d = 1.2; return fade(sweep(440, 30, d, "saw") * env_exp(d, 1.5) * .4 + sweep(220, 15, d, "saw") * .2, .01, .1)
@S("transitions", "reverse_wash", "Reverse noise wash into a cut", "transition between places")
def _(): x = reverb(bp(noise(.2), 500, 6000), 2.0, .95)[::-1]; return fade(x * .8, .1, .01)

# sci-fi
@S("scifi", "laser_zap", "Short sci-fi laser zap", "sci-fi action (fantasy energy, not a real weapon)")
def _(): d = .35; return sweep(2500, 200, d, "sq") * env_exp(d, 10) * .35
@S("scifi", "laser_sweep", "Long laser sweep", "a scanner beam; a shield")
def _(): d = 1.5; return reverb(sweep(300, 3000, d) * adsr(d, .1, .4) * .5, .8, .3)
@S("scifi", "power_up", "Power-up charge", "a machine starting; a hero charging")
def _(): d = 2; return fade(sum(sweep(f, f * 6, d, "saw") for f in (100, 150)) * .2 * (t_(d) / d), .05, .05)
@S("scifi", "power_down", "Power-down", "a ship dying; lights out")
def _(): d = 2.5; return fade(sweep(900, 40, d, "saw") * .3 * env_exp(d, .6), .01, .3)
@S("scifi", "scanner_beep", "Scanner beeping, steady", "computers, med-bays")
def _(): x = silence(4); [place(x, tone(1320, .08) * .3, a) for a in np.arange(.1, 3.9, .5)]; return x
@S("scifi", "teleport_shimmer", "Teleport shimmer", "a portal; something appearing")
def _(): d = 2; x = sum(tone(f, d) * (0.5 + .5 * np.sin(2 * np.pi * r * t_(d))) for f, r in ((1200, 9), (1800, 11), (2400, 13))) * adsr(d, .3, .8) * .2; return reverb(x, 1.5, .4)
@S("scifi", "ship_engine_hum", "Spaceship engine hum", "inside a spaceship")
def _(): d = 10; return fade(sum(tone(f, d, "saw") / i for i, f in enumerate((55, 110.4, 165.3), 1)) * .3 * lp(1 + .2 * noise(d), 3) + lp(noise(d), 300) * .1, 1, 1)
@S("scifi", "ship_alarm", "Ship alarm, rising wail", "emergency on board")
def _(): x = silence(5); [place(x, sweep(500, 900, .9, "saw") * adsr(.9, .02, .1) * .3, a) for a in np.arange(0, 4.5, 1.0)]; return lp(x, 3000)

# cinematic
@S("cinematic", "braam", "Trailer 'braam' (brass-like low blast)", "the title; the big reveal")
def _(): d = 4; x = sum(tone(f, d, "saw") for f in (55, 55.4, 82.4, 110.2)) * adsr(d, .05, 2.5); return reverb(lp(x, 900) * .4, 2, .3)
@S("cinematic", "trailer_hit", "Trailer hit with long tail", "cuts on beats in a trailer edit")
def _(): d = 4; return reverb(thud(45, d) * 1.2 + bp(noise(d), 200, 5000) * env_exp(d, 12) * .6, 2.5, .45)
@S("cinematic", "tension_pulse", "Pulsing tension bed (120 bpm)", "a countdown; a chase")
def _(): d = 8; return fade(tone(73.4, d, "saw") * (np.sin(2 * np.pi * 2 * t_(d)) > .3) * .25 + tone(36.7, d) * .3, .5, 1)
@S("cinematic", "suspense_strings", "Suspense string-like cluster with vibrato", "long suspense, mystery")
def _(): d = 10; x = sum(tone(f, d, "saw") * (1 + .005 * np.sin(2 * np.pi * 5.5 * t_(d) + i)) for i, f in enumerate((196, 207.7, 233.1, 293.7))) ; return fade(lp(x, 1800) * .15, 2.5, 2.5)
@S("cinematic", "explosion_fantasy", "Big fantasy explosion boom with rumble (cinematic, not realistic)", "a magical blast; a fortress falling")
def _(): d = 5; return reverb(lp(noise(d), 300) * env_exp(d, 1.3) * 1.2 + thud(35, d) + hp(noise(d), 1500) * env_exp(d, 15) * .4, 2.5, .3)
@S("cinematic", "sudden_stop", "Everything stops: whoosh cut to silence", "a freeze frame; time stops")
def _(): return np.concatenate([whoosh(.6, 300, 3000, .8) * 1.0, silence(1.5)])

# weapons (cinematic, generic)
@S("weapons", "sword_swing", "Sword swing whoosh (cinematic, generic)", "a fantasy duel; a quick gesture")
def _(): return whoosh(.4, 800, 6000, .5) * 1.2
@S("weapons", "sword_clang", "Two blades clashing (stylised clang)", "a fantasy duel")
def _(): d = 1.5; x = sum(tone(f, d) * env_exp(d, k) for f, k in ((1500, 6), (2350, 7), (3780, 9))) + hp(noise(d), 4000) * env_exp(d, 70); return reverb(x * .6, .8, .2)
@S("weapons", "shield_block", "Wooden shield block thud", "a fantasy battle")
def _(): return reverb(thud(120, .6) + lp(noise(.6), 2500) * env_exp(.6, 25) * .6, .7, .2)

# ui
@S("ui", "click", "Clean UI click", "buttons, text pop-ins")
def _(): return hp(noise(.03), 2000) * env_exp(.03, 250)
@S("ui", "pop", "Bubble pop", "an icon or caption appearing")
def _(): d = .12; return sweep(400, 1400, d) * env_exp(d, 35) * .6
@S("ui", "notification", "Two-note notification", "a message; a fact appearing")
def _(): x = silence(.6); place(x, tone(880, .18) * env_exp(.18, 15) * .4, 0); place(x, tone(1320, .25) * env_exp(.25, 12) * .4, .12); return x
@S("ui", "typewriter_keys", "Typewriter keys and a bell", "a date, a name typed on screen")
def _(): x = silence(2.4); [place(x, hp(noise(.03), 1500) * env_exp(.03, 150) * RNG.uniform(.5, 1), a) for a in np.arange(.05, 1.8, .14)]; place(x, tone(2100, .4) * env_exp(.4, 8) * .3, 1.9); return x
@S("ui", "error_buzz", "Error buzz", "a wrong answer; denied")
def _(): d = .4; return lp(tone(110, d, "sq") * .3, 2000) * adsr(d, .01, .05)
@S("ui", "success_chime", "Success chime (rising arpeggio)", "a right answer; a level-up")
def _(): x = silence(1); [place(x, tone(f, .4) * env_exp(.4, 9) * .35, a) for f, a in ((523, 0), (659, .08), (784, .16), (1046, .24))]; return reverb(x, .6, .2)


def main():
    rows = []
    tmp = tempfile.mkdtemp()
    for folder, id_, fn, desc, use in L:
        x = fade(norm(np.nan_to_num(fn())), 0.002, 0.03)
        os.makedirs(os.path.join(OUT, folder), exist_ok=True)
        wav = os.path.join(tmp, id_ + ".wav")
        wavfile.write(wav, SR, (x * 32767).astype(np.int16))
        mp3 = os.path.join(OUT, folder, id_ + ".mp3")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-c:a", "libmp3lame", "-b:a", "128k", mp3], check=True)
        rows.append((folder, id_, len(x) / SR, desc, use))
    with open(os.path.join(OUT, "CATALOG.md"), "w", encoding="utf-8") as f:
        f.write("# Sound-effects library\n\nEvery file here was synthesized by `scripts/sfx_synth.py` (no samples, no downloads): original and free to use.\n"
                "They are stylised; for realistic recordings use the ElevenLabs prompts in `prompts/audio_prompts.md`.\n"
                "SFX ids are stable: refer to them as `SFX:<folder>/<id>`.\n\n| SFX id | Length | What it is | Use it for |\n|---|---|---|---|\n")
        for folder, id_, d, desc, use in rows:
            f.write(f"| `{folder}/{id_}` | {d:.1f} s | {desc} | {use} |\n")
    print(len(rows), "sounds ->", OUT)

if __name__ == "__main__":
    main()
