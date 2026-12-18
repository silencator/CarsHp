# Synthesised sound effects for The Beast (no third-party samples, no licence needed).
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
def rumble(l):
    n = int(SR * l); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * 42 * t + .6 * np.sin(2 * np.pi * 7 * t)) + .5 * np.sin(2 * np.pi * 84 * t) + .3 * lp(rng.standard_normal(n), 80)
    return x * np.minimum(t / .3, 1) * np.minimum((l - t) / .6, 1) * .35
def crack():
    n = int(SR * .5); x = rng.standard_normal(n) * env(n, .0005, .05) + lp(rng.standard_normal(n), 2) * env(n, .001, .15) * .5
    return x * .6
def hiss(l):
    n = int(SR * l); t = np.arange(n) / SR; x = rng.standard_normal(n) - lp(rng.standard_normal(n), 8)
    return x * np.minimum(t / .1, 1) * np.minimum((l - t) / .2, 1) * .12
def bubble():
    n = int(SR * .09); t = np.arange(n) / SR; f = 500 + 1400 * t / .09
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .03) * .4
# camera moves
for c in [10.95, 17.35, 25.5, 35.2, 43.9, 48.7, 59.0]: add(whoosh(.8), c - .05, .9)
# S1: engine rumble from frame 1, x-ray scan, flags, push-in, headlight flash
add(rumble(11.2), 0, .55)
add(riser(1.2), wt(5) - .1, .5); add(whoosh(.6), wt(11) - .75, .35)
add(pop(), wt(17) - .05, .6); add(whoosh(.6), wt(19) - .25, .4); add(whoosh(.6), wt(27) - .1, .35)
add(pop(), wt(29) - .03, .5); add(pop(), wt(30) + .2, .5)
# S2: rolls onto the scale, needle, armor plates
add(rumble(1.3), 10.95, .4); add(thud(), wt(36) + .1, .8)
for k in range(16): add(tick(), wt(41) - .1 + k * .065, .3)
for k in range(3): add(thud(), wt(49) - .6 + k * .12 + .32, .9); add(click(), wt(49) - .6 + k * .12 + .32, .5)
# S3: door swing, glass sheets, bullet
add(whoosh(.9), wt(51) - .15, .5); add(thud(), wt(51) + .7, .5)
add(ching(), wt(62), .25)
add(click(), wt(64) + .25, .6)
for k in range(1, 5): add(click(), wt(65) - .12 + k * .13, .6)
add(whoosh(.25), wt(68) - .18, .6); add(crack(), wt(68) + .12, 1.0)
for k in range(5): add(tick(), wt(68) + .4 + k * .06, .35)
# S4: window button, lock, air, oxygen
add(click(), wt(74), .8); add(tick(), wt(74) + .05, .6)
add(scribble(1.0), wt(79) - .1, .4); add(click(), wt(80), 1.0); add(thud(), wt(80) + .02, .3)
add(hiss(2.2), wt(82) - .3, .7)
for k in range(10): add(bubble(), wt(92) - .1 + k * .14, .5)
# S5: hit, run-flat, medical, fridge door
add(thud(), wt(97), 1.0); add(crack(), wt(97), .6); add(rumble(3.5), wt(97) + .2, .4)
add(pop(), wt(101) - .1, .6); add(pop(), wt(110) - .1, .5)
add(click(), wt(115) - .1, .8); add(whoosh(.5), wt(115) - .05, .4); add(hum(.8), wt(115), .4)
for i in range(4): add(pop(), wt(118) + i * .1, .4)
# S6: receipt printer, total rolls, ching
for k in range(40): add(tick(), 44.2 + k * .032, .35)
for k in range(22): add(tick(), wt(129) - .05 + k * .05, .3)
add(ching(), wt(131) + .3, .7)
for k in range(8): add(tick(), wt(132) - .05 + k * .04, .3)
# S7: pills, escorts, clones, swaps, question marks
for i in range(4): add(pop(), 49.0 + i * .08, .45)
add(whoosh(.6), wt(140) - .1, .4)
add(rumble(2.0), wt(144) - .1, .45); add(whoosh(.7), wt(147) - .1, .5)
for ts in [57.0, 57.55, 58.1]: add(whoosh(.45), ts, .45)
for k in range(3): add(pop(), wt(161) + k * .1, .55)
# S8: rows tick in, redaction, stamp, end
for i in range(5): add(tick(), 59.35 + i * .12, .45)
for i in range(5): add(scribble(.3), wt(167) - .15 + i * .13, .6)
add(thud(), wt(173) + .23, 1.0); add(click(), wt(173) + .23, .6)
add(hum(1.2), wt(175), .35)
out /= np.abs(out).max() + 1e-9
with wave.open('sfx/sfx.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * .9 * 32767).astype(np.int16).tobytes())
print('sfx', round(dur, 1), 's')
