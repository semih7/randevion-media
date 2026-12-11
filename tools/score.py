"""Reels için videoya kilitli müzik (FluidR3 GM ses bankası + fluidsynth).

Kullanım:
  python3 tools/score.py spec.json out.wav
spec.json: {"dur":17, "transitions":[2.8,9.4,13.2], "hits":[3.0,3.8,...], "neg":[7.5],
            "end":13.2, "seed":3, "mood":"upbeat"|"warm"}
- transitions: yeni sahnenin göründüğü anlar (whoosh + vuruş).
- hits: ekrana öğe geldiği anlar (melodik nota, akora uygun, yükselen).
- neg: "olumsuz" anlar (üstü çizilen mit, "dolu" uyarısı): timpani/alçak vuruş.
- end: logo sahnesinin başladığı an (tam giriş + final akoru).
Tempo, sahne geçişleri vuruşa en yakın düşecek şekilde 88–124 BPM arasında seçilir.
Gerekli: apt-get install fluidsynth fluid-soundfont-gm ; pip install mido
"""
import json, sys, subprocess, tempfile, os
import numpy as np, mido

SF = "/usr/share/sounds/sf2/FluidR3_GM.sf2"
spec = json.load(open(sys.argv[1])); out = sys.argv[2]
dur = spec["dur"]; tr = spec.get("transitions", []); hits = spec.get("hits", [])
neg = spec.get("neg", []); end = spec.get("end", tr[-1] if tr else dur - 4)
seed = spec.get("seed", 1); mood = spec.get("mood", "upbeat")
rng = np.random.default_rng(seed)

# --- tempo: geçişler vuruşa en yakın
def cost(bpm):
    b = 60 / bpm
    return sum(min(t % b, b - t % b) for t in tr)
lo, hi = (88, 108) if mood == "warm" else (100, 124)
bpm = min(np.arange(lo, hi + 0.01, 0.5), key=cost)
B = 60 / bpm
q = lambda t: round(t / B) * B  # en yakın vuruş

KEYS = [0, 2, 5, 7, 9, 3]  # C, D, F, G, A, Eb transpozisyonu
key = KEYS[seed % len(KEYS)]
PROGS = [[(0, "M"), (7, "M"), (9, "m"), (5, "M")],   # I V vi IV
         [(9, "m"), (5, "M"), (0, "M"), (7, "M")],   # vi IV I V
         [(0, "M"), (9, "m"), (5, "M"), (7, "M")],   # I vi IV V
         [(5, "M"), (7, "M"), (4, "m"), (9, "m")]]   # IV V iii vi
prog = PROGS[seed % len(PROGS)]
def triad(r, kind):
    return [r, r + (4 if kind == "M" else 3), r + 7]
if mood == "warm":
    inst = dict(chords=0, bass=33, pad=89, lead=11, spark=9)    # piyano, parmak bas, pad, vibrafon, çan
else:
    inst = dict(chords=[4, 4, 24, 4][seed % 4], bass=[38, 39, 38, 33][seed % 4], pad=89,
                lead=[12, 11, 12, 45][seed % 4], spark=9)        # e.piyano/naylon gitar, synth bas, marimba/vibrafon/pizz
CH = dict(chords=0, bass=1, pad=2, lead=3, spark=4, timp=5, rcym=6, strings=7)
progs = {CH["chords"]: inst["chords"], CH["bass"]: inst["bass"], CH["pad"]: inst["pad"],
         CH["lead"]: inst["lead"], CH["spark"]: inst["spark"], CH["timp"]: 47, CH["rcym"]: 119, CH["strings"]: 48}

ev = []  # (sec, ch, note, vel, dursec)
def N(t, ch, n, v, d):
    if t < dur + 0.5: ev.append((max(0.0, t), ch, int(n), int(max(1, min(127, v))), d))

start = tr[0] if tr else 0.0            # groove başlangıcı (ilk geçiş)
bar = 4 * B
def chord_at(t):
    i = int(max(0, t) // bar) % len(prog); r, k = prog[i]
    return triad(48 + key + r, k), 36 + key + r if r < 7 else 36 + key + r - 12

# intro: t=0'da parıltı + pad (kancayla birlikte ses hemen başlasın)
c0, _ = chord_at(0)
for i, n in enumerate([c0[0] + 24, c0[1] + 24, c0[2] + 24, c0[0] + 36]):
    N(i * 0.06, CH["spark"], n, 85, 1.6)
N(0, 9, 36, 95, 0.4); N(0, 9, 49, 55, 2)
for n in c0: N(0, CH["pad"], n + 12, 62, start + 0.3)
b = B
while b < start - 0.05:                  # intro'da hafif shaker
    N(b, 9, 70, 50, 0.2); b += B / 2 if mood == "upbeat" else B

# groove: ilk geçişten logo sahnesine kadar
vel = 1.0 if mood == "upbeat" else 0.8
t = q(start) if abs(q(start) - start) < 0.12 else start
beat_i = 0
while t < end - 0.02:
    c, r = chord_at(t); pos = beat_i % 4
    if mood == "upbeat":
        if pos in (0, 2): N(t, 9, 36, 108 * vel, 0.4)
        if pos == 2: N(t + B / 2, 9, 36, 78, 0.2)
        if pos in (1, 3): N(t, 9, 39, 92, 0.3)
        N(t, 9, 42, 66, 0.15); N(t + B / 2, 9, 46 if pos == 3 else 42, 58, 0.15)
        N(t, CH["bass"], r, 98, B * 0.45); N(t + B / 2, CH["bass"], r + (12 if pos % 2 else 0), 82, B * 0.45)
        for n in c: N(t + B / 2, CH["chords"], n + 12, 70, B * 0.4)
    else:
        if pos == 0: N(t, 9, 36, 88, 0.4)
        if pos == 2: N(t, 9, 37, 70, 0.3)   # rimshot
        N(t, 9, 42, 48, 0.15)
        if pos in (0, 2): N(t, CH["bass"], r, 88, B * 1.8)
        if pos == 0:
            for k, n in enumerate(c): N(t + k * 0.03, CH["chords"], n + 12, 72, bar * 0.9)
    if pos == 0:
        for n in c: N(t, CH["pad"], n + 12, 55, bar)
    t += B; beat_i += 1

# geçişler: reverse cymbal tam geçişte zirve yapar (~1.3 sn) + crash/kick
for i, x in enumerate(tr):
    N(x - 1.3, CH["rcym"], 60, 70 if x != end else 92, 1.3)
    N(x, 9, 49, 80 if x != end else 112, 1.5); N(x, 9, 36, 100, 0.3)

# öğe vuruşları: akora uygun, yükselen melodik notalar (tam karede)
last_scene = None; step = 0
for h in sorted(hits):
    sc = sum(1 for x in tr if x <= h + 0.05)
    if sc != last_scene: step = 0; last_scene = sc
    c, _ = chord_at(h)
    tones = [c[0] + 24, c[1] + 24, c[2] + 24, c[0] + 36, c[1] + 36]
    N(h, CH["lead"], tones[min(step, 4)], 104, 0.6); step += 1
for x in neg:
    N(x, CH["timp"], 38 + key % 12, 118, 1.2); N(x, CH["strings"], 38 + key % 12, 80, 1.0)

# final: logo sahnesi tam giriş, sonra final akoru çınlar
c, r = chord_at(end); t = q(end) if abs(q(end) - end) < 0.12 else end
fin = dur - 1.0
k = 0
while t < fin - B and mood == "upbeat":
    pos = k % 4
    if pos in (0, 2): N(t, 9, 36, 112, 0.4)
    if pos in (1, 3): N(t, 9, 39, 96, 0.3)
    N(t, 9, 42, 66, 0.15); N(t + B / 2, 9, 42, 58, 0.15)
    N(t, CH["bass"], r, 100, B * 0.45); N(t + B / 2, CH["bass"], r + 12, 84, B * 0.45)
    for n in c: N(t + B / 2, CH["chords"], n + 12, 74, B * 0.4)
    t += B; k += 1
tonic = triad(48 + key + prog[0][0], prog[0][1])
tf = max(end + 0.6, min(t, fin - 0.4)) if mood == "upbeat" else max(end + 0.6, fin - 2.2)
fd = max(2.0, dur - tf + 0.3)
N(tf, 9, 49, 90, fd); N(tf, CH["bass"], 36 + key + prog[0][0] - (12 if prog[0][0] >= 7 else 0), 96, fd)
for j, n in enumerate(tonic):
    N(tf, CH["chords"], n + 12, 88, fd); N(tf, CH["pad"], n + 12, 66, fd); N(tf + j * 0.07, CH["spark"], n + 36, 88, fd)
if mood == "warm":
    for n in c: N(end, CH["chords"], n + 12, 80, tf - end)
    x = end
    while x < tf - 0.05:
        N(x, 9, 42, 50, 0.15); N(x, CH["bass"], r, 84, B * 0.9); x += B

# --- MIDI yaz (120 BPM sabit tik, saniye → tik)
TPB = 480; sec2tick = lambda s: int(round(s * 2 * TPB))
m = mido.MidiFile(ticks_per_beat=TPB); trk = mido.MidiTrack(); m.tracks.append(trk)
trk.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(120), time=0))
msgs = [(0, mido.Message("program_change", channel=c_, program=p)) for c_, p in progs.items()]
msgs += [(0, mido.Message("control_change", channel=c_, control=91, value=v)) for c_, v in [(0, 45), (2, 70), (3, 50), (4, 60), (7, 60)]]
msgs += [(0, mido.Message("control_change", channel=c_, control=7, value=v)) for c_, v in
         [(0, 86), (1, 100), (2, 66), (3, 104), (4, 92), (5, 108), (6, 86), (7, 76), (9, 108)]]
for s, ch, n, v, d in ev:
    msgs.append((sec2tick(s), mido.Message("note_on", channel=ch, note=n, velocity=v)))
    msgs.append((sec2tick(s + d) - 1, mido.Message("note_off", channel=ch, note=n, velocity=0)))
msgs.sort(key=lambda x: (x[0], x[1].type == "note_on"))
last = 0
for tk, msg in msgs:
    trk.append(msg.copy(time=max(0, tk - last))); last = max(last, tk)
with tempfile.TemporaryDirectory() as d:
    mid = os.path.join(d, "s.mid"); raw = os.path.join(d, "s.wav"); m.save(mid)
    subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.9", "-F", raw, "-r", "44100", SF, mid],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af",
                    f"atrim=0:{dur},afade=t=out:st={dur-0.9}:d=0.9,acompressor=threshold=-18dB:ratio=3:attack=5:release=120,"
                    "loudnorm=I=-14:TP=-1.5:LRA=9,aresample=44100", out], check=True)
print(f"{out}: {bpm} BPM, anahtar +{key}, mood {mood}")
