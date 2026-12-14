# Synthesised sound effects, made from scratch here (no third-party samples, no licence needed).
# Run from the video folder: python sfx/make_sfx.py  ->  sfx/sfx.wav (48 kHz, 16-bit)
import json, wave, numpy as np
SR = 48000; W = json.load(open('words.json')); wt = lambda i: W[i]['s']
dur = W[-1]['e'] + 2.0; out = np.zeros(int(SR * dur)); rng = np.random.default_rng(11)
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(t / a, 1) * np.exp(-t / d)
def lp(x, k): return np.convolve(x, np.ones(k) / k, 'same')
def whoosh(l=0.7):
    n = int(SR * l); t = np.arange(n) / SR; x = rng.standard_normal(n)
    return (lp(x, 6) - lp(x, 60)) * np.sin(np.pi * t / l) ** 2 * .5
def pop():
    n = int(SR * .12); t = np.arange(n) / SR; f = 900 * np.exp(-t * 30) + 380
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .03)
def ching():
    n = int(SR * 1.0); t = np.arange(n) / SR
    return sum(a * np.sin(2 * np.pi * f * t) for f, a in [(2093, 1), (2637, .7), (3136, .5), (4186, .3)]) * env(n, .002, .22) * .35
def thud():
    n = int(SR * .35); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 70 * t) + .3 * lp(rng.standard_normal(n), 20)) * env(n, .003, .08)
def tick():
    n = int(SR * .05); return lp(rng.standard_normal(n), 2) * env(n, .0005, .006) * .8
def click():
    n = int(SR * .08); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1600 * t) * .5 + lp(rng.standard_normal(n), 3)) * env(n, .0005, .012) * .6
def scribble(l):
    n = int(SR * l); t = np.arange(n) / SR; x = lp(rng.standard_normal(n), 3) - lp(rng.standard_normal(n), 30)
    return x * (.5 + .5 * np.abs(np.sin(2 * np.pi * 7 * t))) * np.minimum(t / .05, 1) * np.minimum((l - t) / .05, 1) * .35
def drill(l):
    n = int(SR * l); t = np.arange(n) / SR; f = 820 + 30 * np.sin(2 * np.pi * 3 * t)
    x = sum(a * np.sin(2 * np.pi * np.cumsum(f * k) / SR) for k, a in [(1, 1), (2, .4), (3, .2)]) + .25 * (lp(rng.standard_normal(n), 2))
    return x * np.minimum(t / .15, 1) * np.minimum((l - t) / .2, 1) * .18
def riser(l):
    n = int(SR * l); t = np.arange(n) / SR; f = 220 * 2 ** (t / l * 1.5)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * (t / l) ** 1.5 * np.minimum((l - t) / .1, 1) * .25
def hum(l):
    n = int(SR * l); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 110 * t) + .5 * np.sin(2 * np.pi * 220 * t)) * np.minimum(t / .1, 1) * np.exp(-t / .5) * .3
def add(x, t, g):
    i = int(t * SR); x = x[: len(out) - i]; out[i:i + len(x)] += x * g
# camera moves
for c in [9.42, 21.4, 28.6, 34.8, 44.3, wt(102) - .15, wt(113) + .35]: add(whoosh(.8), c - .05, .9)
# scene 1: tag flip, coins, teardown, labels
add(whoosh(.4), wt(11) - .1, .45)
for i in range(5): add(pop(), wt(14) + i * .12, .5)
add(whoosh(.6), wt(22) - .05, .7); add(thud(), wt(22) + .5, .6)
for k in range(5): add(tick(), wt(22) + .4 + k * .08, .45)
# scene 2: chip, pen, bills, dial
add(pop(), wt(25) + .1, .6); add(scribble(1.35), wt(26), .8)
for i in range(14): add(tick(), wt(33) + i * .16 + .32, .55)
add(pop(), wt(38) - .1, .6)
for k in range(24): add(tick(), wt(40) + k * (wt(43) + .4 - wt(40)) / 24, .3)
add(ching(), wt(40), .6)
# scene 3: milling, crosses, falls, glint
add(drill(27.9 - wt(47) + .1), wt(47) - .1, 1)
for i in [56, 59]: add(scribble(.25), wt(i), .7); add(scribble(.25), wt(i) + .12, .7)
add(thud(), wt(57) + .3, .5); add(thud(), wt(59) + 1.0, .5)
for k in range(4): add(tick(), wt(59) + .95 + k * .07, .4)
add(ching(), 28.05, .35)
# scene 4: price line riser, split-flap clacks
add(riser(wt(68) - wt(61) + .4), wt(61) - .2, .8)
for i in range(6):
    for k in range(4): add(click(), wt(74) - .25 + i * .08 + k * .05, .55)
add(ching(), wt(74), .5)
# scene 5: coin, cut, wedge, bills, split
add(ching(), 34.95, .35); add(whoosh(.3), wt(77) - .05, .6); add(pop(), wt(83) - .1, .7)
for i in range(11): add(tick(), wt(89) + i * .07 + .2, .5)
add(whoosh(.5), wt(93) - .25, .5); add(ching(), wt(93), .7)
# scene 6: screen on, cursor clicks, footsteps, tags, bubble, payoff
add(hum(.8), wt(100), .6); add(click(), wt(100), .6)
for c in [wt(109) - .05, wt(111) + .05, wt(113)]: add(click(), c, 1)
add(ching(), wt(109), .6)
for k in range(9): add(tick(), wt(113) + .6 + .1 + k * .14, .3)
for i in range(3): add(pop(), wt(121) + i * .18, .6)
add(pop(), wt(129), .6); add(whoosh(.7), wt(135) - .1, .6); add(ching(), wt(135) + .3, .8)
for k in range(6): add(tick(), wt(135) + .4 + k * .22, .3)
out /= np.abs(out).max() + 1e-9
with wave.open('sfx/sfx.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * .9 * 32767).astype(np.int16).tobytes())
print('sfx', round(dur, 1), 's')
