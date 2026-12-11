import numpy as np, wave, sys

SR = 44100
DUR = 45.0
BPM = 120
BEAT = 60 / BPM
N = int(SR * DUR)
t = np.arange(N) / SR
out = np.zeros(N)
rng = np.random.default_rng(7)

def env(n, a, r):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] *= np.linspace(1, 0, nr)
    return e

def add(sig, start):
    i = int(start * SR)
    j = min(N, i + len(sig))
    out[i:j] += sig[: j - i]

def lowpass(x, k):
    # simple one-pole smoothing, k in (0,1]
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x):
        acc += k * (v - acc); y[i] = acc
    return y

def note(f):
    return 440 * 2 ** ((f - 69) / 12)

# Am F C G, 2 bars (4s) each
chords = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]
roots = [45, 41, 36, 43]

# Pad: whole piece, soft saw-ish stack
for k in range(int(DUR / 4) + 1):
    c = chords[k % 4]
    n = int(4.2 * SR); tt = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * note(m) * tt) + 0.3 * np.sin(4 * np.pi * note(m) * tt) for m in c)
    add(0.05 * s * env(n, 0.6, 0.8), k * 4)

# Kick: 6s to end; four on the floor
def kick():
    n = int(0.35 * SR); tt = np.arange(n) / SR
    f = 50 + 90 * np.exp(-tt * 30)
    return 0.9 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9)

def hat():
    n = int(0.05 * SR)
    x = rng.standard_normal(n)
    x = x - lowpass(x, 0.5)
    return 0.12 * x * np.exp(-np.arange(n) / SR * 80)

def clap():
    n = int(0.2 * SR)
    x = rng.standard_normal(n)
    x = x - lowpass(x, 0.2)
    return 0.3 * x * np.exp(-np.arange(n) / SR * 22)

K, H, C = kick(), hat(), clap()
b = 0.0
while b < DUR - 0.01:
    if 6 <= b < 43.5:
        add(K, b)
        add(H, b + BEAT / 2)
    if 13 <= b < 43.5 and int(round(b / BEAT)) % 2 == 1:
        add(C, b)
    b += BEAT

# Bass from 6s: eighth notes on chord root
for k in range(int(6 / 4), int(43.5 / 4) + 1):
    f = note(roots[k % 4])
    for e in range(16):
        st = k * 4 + e * BEAT / 2
        if st < 6 or st >= 43.5:
            continue
        n = int(0.22 * SR); tt = np.arange(n) / SR
        s = np.sign(np.sin(2 * np.pi * f * tt)) * 0.5 + np.sin(2 * np.pi * f * tt)
        add(0.12 * s * np.exp(-tt * 8), st)

# Riser into the proposal (29-31s) and into the payoff (37-39s)
for a, bb in [(29, 31), (37, 39)]:
    n = int((bb - a) * SR); tt = np.arange(n) / SR
    x = rng.standard_normal(n)
    x = x - lowpass(x, 0.3)
    add(0.12 * x * (tt / tt[-1]) ** 2, a)

# Impact hits at 31 and 39
for at in (31, 39):
    add(1.2 * K, at)
    n = int(1.5 * SR); tt = np.arange(n) / SR
    add(0.2 * np.sin(2 * np.pi * 55 * tt) * np.exp(-tt * 2.5), at)

# Master: fade in, fade out, normalize, soft clip
fade = np.ones(N)
fi, fo = int(0.5 * SR), int(1.5 * SR)
fade[:fi] = np.linspace(0, 1, fi)
fade[-fo:] = np.linspace(1, 0, fo)
out *= fade
out = np.tanh(out * 1.2)
out /= np.max(np.abs(out)) / 0.85
pcm = (out * 32767).astype(np.int16)
stereo = np.column_stack([pcm, pcm]).ravel()
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(stereo.tobytes())
print("ok")
