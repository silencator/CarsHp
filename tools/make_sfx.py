# Synthesised sound effects (made here from scratch: no third-party samples, no licence needed).
# Copy into a video folder as sfx/make_sfx.py and run it from that folder. The sound generators
# (whoosh, pop, ching, thud, tick, click) are reusable; the CUE LIST below (the add(...) lines) is
# from the TikTok example video: rewrite it for each new video, using its word indices from words.json.
# For cars, consider adding new generators (engine rumble = low saw wave + noise, tyre screech, gear click).
# Mix: ffmpeg -i assets/voice.mp3 -af loudnorm=I=-14:TP=-2 -ar 48000 v.wav ; ffmpeg -i sfx/sfx.wav -af volume=-21dB -ar 48000 s.wav ;
#      ffmpeg -i v.wav -i s.wav -filter_complex amix=inputs=2:normalize=0:duration=longest -ar 48000 assets/mix.wav
import json, numpy as np, soundfile as sf
SR = 48000; W = json.load(open('words.json')); wt = lambda i: W[i]['s']
dur = W[-1]['e'] + 2.0; out = np.zeros(int(SR * dur))
rng = np.random.default_rng(7)
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(t / a, 1) * np.exp(-t / d)
def lp(x, k): return np.convolve(x, np.ones(k) / k, 'same')
def whoosh(l=0.7):
    n = int(SR * l); t = np.arange(n) / SR; x = rng.standard_normal(n)
    x = lp(x, 6) - lp(x, 60); e = np.sin(np.pi * t / l) ** 2; return x * e * 0.5
def pop():
    n = int(SR * .12); t = np.arange(n) / SR; f = 900 * np.exp(-t * 30) + 380
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .03)
def ching():
    n = int(SR * 1.0); t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * t) for f, a in [(2093, 1), (2637, .7), (3136, .5), (4186, .3)])
    return x * env(n, .002, .22) * .35
def thud():
    n = int(SR * .35); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 70 * t) + .3 * lp(rng.standard_normal(n), 20)) * env(n, .003, .08)
def tick():
    n = int(SR * .05); return lp(rng.standard_normal(n), 2) * env(n, .0005, .006) * .8
def click():
    n = int(SR * .08); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1600 * t) * .5 + lp(rng.standard_normal(n), 3)) * env(n, .0005, .012) * .6
def add(x, t, g):
    i = int(t * SR); x = x[: len(out) - i]; out[i:i + len(x)] += x * g
cuts = [wt(30)-.1, wt(64)-.25, wt(94)-.2, wt(120)-.15, wt(139)-.2, wt(161)-.25, wt(172)-.2]
for c in cuts: add(whoosh(.8), c - .05, .9)
for c in [wt(20)-.1, wt(21)+.1, wt(23)]: add(whoosh(.45), c, .5)
for i in [16, 18, 24, 44, 47, 62, 77, 84, 110, 115]: add(pop(), wt(i) - .02, .8)
for i in [4, 93, 171]: add(ching(), wt(i), 1)
for i in [74, 166]: add(thud(), wt(i), 1)
for k in [.35, 1.4]: add(thud(), wt(124) + k, .7)
for k in range(7): add(tick(), wt(156) + k * .22 + .25, .7)
for k in range(6): add(tick(), wt(93) - .15 + k * .1 + .4, .5)
add(click(), wt(63) + .1, 1)
for k in range(10): add(tick(), wt(37) - .3 + .2 + k * .14, .25)   # footsteps
for k in range(5): add(tick(), wt(64) - .25 + k * .16, .25)
out /= np.abs(out).max() + 1e-9
import os; os.makedirs('sfx', exist_ok=True)
sf.write('sfx/sfx.wav', (out * .9).astype(np.float32), SR)
