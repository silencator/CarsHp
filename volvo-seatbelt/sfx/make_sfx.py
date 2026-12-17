# Synthesised sound effects, made from scratch here (no third-party samples, no licence needed).
# Run from the video folder: python sfx/make_sfx.py  ->  sfx/sfx.wav (48 kHz, 16-bit)
import json, wave, numpy as np
SR = 48000; W = json.load(open('words.json')); wt = lambda i: W[i]['s']
dur = 101.2; out = np.zeros(int(SR * dur)); rng = np.random.default_rng(7)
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
def thud(f=70):
    n = int(SR * .35); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + .3 * lp(rng.standard_normal(n), 20)) * env(n, .003, .08)
def tick():
    n = int(SR * .05); return lp(rng.standard_normal(n), 2) * env(n, .0005, .006) * .8
def click():
    n = int(SR * .08); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1600 * t) * .5 + lp(rng.standard_normal(n), 3)) * env(n, .0005, .012) * .6
def beep(f, l=.22):
    n = int(SR * l); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + .25 * np.sin(4 * np.pi * f * t)) * np.minimum(t / .005, 1) * np.minimum((l - t) / .03, 1) * .35
def scribble(l):
    n = int(SR * l); t = np.arange(n) / SR; x = lp(rng.standard_normal(n), 3) - lp(rng.standard_normal(n), 30)
    return x * (.5 + .5 * np.abs(np.sin(2 * np.pi * 7 * t))) * np.minimum(t / .05, 1) * np.minimum((l - t) / .05, 1) * .35
def riser(l):
    n = int(SR * l); t = np.arange(n) / SR; f = 220 * 2 ** (t / l * 1.5)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * (t / l) ** 1.5 * np.minimum((l - t) / .1, 1) * .25
def hum(l):
    n = int(SR * l); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 110 * t) + .5 * np.sin(2 * np.pi * 220 * t)) * np.minimum(t / .1, 1) * np.exp(-t / .5) * .3
def rumble(l, f0=42, f1=42, fade=.4):
    # flat-six-ish engine note: low fundamental with uneven firing pulses
    n = int(SR * l); t = np.arange(n) / SR; f = f0 + (f1 - f0) * (t / l) ** 1.3
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + .6 * np.sin(2 * ph) + .35 * np.sin(3 * ph + .5) + .25 * lp(rng.standard_normal(n), 40) * (1 + np.sin(3 * ph))
    return x * np.minimum(t / .15, 1) * np.minimum((l - t) / fade, 1) * .3
def screech(l):
    n = int(SR * l); t = np.arange(n) / SR; f = 1150 + 180 * np.sin(2 * np.pi * 5 * t) - 300 * t / l
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (.6 + .4 * lp(rng.standard_normal(n), 200) * 6) + .4 * (lp(rng.standard_normal(n), 3) - lp(rng.standard_normal(n), 12))
    return np.clip(x, -1.5, 1.5) * np.minimum(t / .04, 1) * np.minimum((l - t) / .3, 1) * .16
def gravel(l):
    n = int(SR * l); t = np.arange(n) / SR; x = lp(rng.standard_normal(n), 4) * (rng.random(n) > .985) * 6 + lp(rng.standard_normal(n), 25)
    return x * np.exp(-t / (l * .5)) * .35
def beat():
    return np.concatenate([thud(55), np.zeros(int(SR * .0))])
def add(x, t, g):
    i = int(t * SR)
    if i < 0: x = x[-i:]; i = 0
    x = x[: len(out) - i]; out[i:i + len(x)] += x * g
def jet(l):  # a jet passing: filtered noise with a falling tone
    n = int(SR * l); t = np.arange(n) / SR; x = lp(rng.standard_normal(n), 3) - lp(rng.standard_normal(n), 40)
    f = 900 - 500 * t / l; tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * .15
    return (x * .6 + tone) * np.sin(np.pi * t / l) ** 2 * .5
def crash():  # impact: low thud + crunch noise burst + scattered debris ticks
    n = int(SR * 1.2); t = np.arange(n) / SR; x = (lp(rng.standard_normal(n), 2) - lp(rng.standard_normal(n), 30)) * np.exp(-t / .12) * 1.2
    x += np.sin(2 * np.pi * 52 * t) * np.exp(-t / .2) * 1.2
    for k in range(10):
        i = int(SR * (.15 + rng.random() * .9)); tk = tick()[: n - i]; x[i:i + len(tk)] += tk * .6
    return x * .6
def pfft(l=.5):  # parachute opening / soft air
    n = int(SR * l); t = np.arange(n) / SR; return lp(rng.standard_normal(n), 12) * np.exp(-t / .12) * np.minimum(t / .01, 1) * .8

# ---- cues (word indices from words.json; scene changes match TRT in index.html) ----
TRT = [wt(23) - .55, wt(44) - .35, wt(62) - .25, wt(78) - .1, wt(111) - .35, wt(137) - .3, wt(160) - .3, wt(168) - .35, wt(188) - .4, wt(204) - .3, wt(221) - .35, wt(237) - .3, wt(256) - .35]
for k, c in enumerate(TRT): add(whoosh(1.0 if k != 3 else 1.6), c - .05, .55)
add(whoosh(2.0), wt(269) - .3, .5); add(riser(2.2), 98.9, .5)
# A: lines to every car, gifts fly out, $0, crossed-out icons
add(scribble(.4), wt(4), .4)
for k in range(5): add(pop(), wt(11) - .05 + .12 * k + .75, .5)
add(whoosh(.5), wt(11) - .1, .4); add(ching(), wt(14) - .05, .7)
add(pop(), wt(16) - .05, .7); add(pop(), wt(19) - .05, .7); add(tick(), wt(18) + .1, 1); add(tick(), wt(21) + .1, 1)
# B: driving, pin, clock, rivals get gifts, bubble
add(rumble(6.8, 40, 44), TRT[0], .5); add(pop(), wt(26) - .1, .7); add(tick(), wt(29), .8)
for k in range(10): add(tick(), wt(29) + .1 + k * .1, .4)
for k in range(3): add(pop(), wt(40) + .55 + k * .14, .5)
add(pop(), wt(42), .6)
# C1: door, footsteps, badge, typing, bubble
add(click(), wt(55) - .2, .8)
for k in range(6): add(tick(), wt(54) - .3 + k * .32, .5)
add(pop(), wt(57) - .05, .7)
for k in range(11): add(click(), wt(60) - .05 + k * .05, .35)
add(pop(), wt(62), .6)
# C2: jets, ejections, chutes
add(jet(3.0), wt(65) - 1.6, .6); add(thud(90), wt(65) - .02, .8); add(pfft(), wt(65) + .45, .7)
add(jet(2.4), wt(73) - 1.5, .45); add(thud(110), wt(74) - .05, .5); add(jet(2.2), wt(74) - 1.3, .45); add(thud(110), wt(75) + .05, .5)
add(pfft(), TRT[3] + 2.1, .5); add(thud(60), TRT[3] + 2.3, .6)
# D: labels, idle, crash, warning
add(rumble(6.5, 36, 36), TRT[3] + 1.5, .35); add(pop(), wt(90), .5); add(pop(), wt(96), .5)
add(rumble(.8, 40, 75, .1), wt(102) - .3, .6); add(crash(), wt(104) - .02, 1); add(pop(), wt(109) - .1, .6)
# E: buckle slides, straps, three points, click
add(scribble(.6), wt(112), .35); add(whoosh(.5), wt(120) - .1, .35); add(whoosh(.7), wt(124) - .1, .35)
for k in range(3): add(pop(), wt(128) + k * .14, .6)
add(scribble(.5), wt(131) - .1, .3); add(pop(), wt(134), .5); add(click(), wt(136), 1.2)
# E2: tip card, strap slides, check, X, FIXED stamp
add(pop(), wt(137), .6); add(whoosh(.6), wt(145) - .2, .35); add(ching(), wt(149), .4); add(thud(140), wt(153), .5); add(thud(70), wt(159) - .05, .8)
# F: factory line
add(hum(3.5), TRT[6] + .5, .4)
for k in range(6): add(click(), TRT[6] + .6 + k * .5, .3)
add(pop(), wt(161), .6)
# G: dots pop, counter, bars, -75%
for k in range(24): add(tick(), wt(170) + k * .1, .5)
add(ching(), wt(171) + .5, .5); add(whoosh(1.0), wt(175) - .1, .35); add(riser(1.0), wt(175) + .5, .3); add(pop(), wt(180), .8)
# H: stamp, factories rise, copies fly, $0
add(thud(80), wt(191) - .05, 1)
for k in range(5): add(pop(), wt(192) + .1 + k * .1, .4)
for k in range(5): add(whoosh(.5), wt(198) + k * .12, .25); add(tick(), wt(198) + k * .12 + .7, .7)
add(thud(70), wt(203) - .15, .8); add(ching(), wt(203), .5)
# I1: traffic, belt check, ring, shrug
add(rumble(4.8, 34, 34), TRT[9] + .5, .25); add(pop(), wt(214), .6); add(scribble(.6), wt(216), .3); add(whoosh(.4), wt(219) - .3, .3)
# I2: pages tear, pin, gavel, buckles click
for k in range(11): add(scribble(.12), wt(221) - .2 + k * .12, .35)
add(pop(), wt(228) - .1, .6); add(thud(90), wt(228) - .02, 1)
for k in range(4): add(click(), wt(234) + k * .22 + .35, 1.1)
# J1: dots appear, fly into cars
for k in range(30): add(tick(), wt(238) + k * .11, .35)
add(ching(), wt(247), .5); add(whoosh(1.3), wt(249) - .2, .35); add(pop(), wt(255), .6)
# J2: hazard ticks, door, footsteps, ghost
for k in range(10): add(tick(), TRT[12] + .5 + k * .35, .25)
add(click(), wt(259) - .3, .8)
for k in range(6): add(tick(), wt(262) + k * .36, .5)
add(hum(1.5), wt(264) - .2, .3)
add(ching(), wt(281), .5)
out /= np.abs(out).max() + 1e-9
with wave.open('sfx/sfx.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * .9 * 32767).astype(np.int16).tobytes())
print('sfx', round(dur, 1), 's')
