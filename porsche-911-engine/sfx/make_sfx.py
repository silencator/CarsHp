# Synthesised sound effects, made from scratch here (no third-party samples, no licence needed).
# Run from the video folder: python sfx/make_sfx.py  ->  sfx/sfx.wav (48 kHz, 16-bit)
import json, wave, numpy as np
SR = 48000; W = json.load(open('words.json')); wt = lambda i: W[i]['s']
dur = W[-1]['e'] + 2.0; out = np.zeros(int(SR * dur)); rng = np.random.default_rng(7)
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
TR = [8.45, 14.45, 23.62, 29.15, 35.42, 46.85, 52.95, 57.15, 65.25]
for c in TR: add(whoosh(.8), c - .05, .9)
# S1 driving car, x-ray, warning, axle
add(rumble(8.6, 46, 50, .8), 0, .55)
add(whoosh(.4), wt(12) - .15, .5); add(pop(), wt(12) + .15, .5)
add(pop(), wt(17), .6); add(click(), wt(21), .6)
add(scribble(.4), wt(22), .5); add(pop(), wt(24), .6)
# S2 weights drop, checks, 911 drives in
for k in range(3): add(thud(80), wt(34) + .3 + k * .08, .55); add(pop(), wt(38) + .05 + k * .12, .5)
add(rumble(1.6, 40, 62), wt(39), .6)
# S3 sheet, flashes, counter, engine up/down, mass, crowd
add(whoosh(.7), wt(47) - .05, .8)
for i in range(5): add(click(), wt(47) + .25 + i * .22, .7)
for k in range(14): add(tick(), wt(48) + k * (wt(49) + .5 - wt(48)) / 14, .35)
add(whoosh(.5), wt(51) - .1, .5); add(thud(), wt(53) + .4, .8)
for k in range(10): add(tick(), wt(57) + k * .06, .35)
for i in range(3): add(pop(), wt(64) + i * .12, .45)
# S4 lights, launch, arrows
for i in [69, 71, 72]: add(beep(660), wt(i), .6)
add(beep(1320, .4), wt(73) - .05, .6)
add(rumble(3.0, 55, 150, .6), wt(73) - .05, .9)
add(thud(60), wt(74), .5)
# S5 press, power, gauge
add(thud(55), wt(80), .7); add(hum(1.4), wt(89), .6); add(pop(), wt(92) - .25, .5)
# S6 tag, push, snap, screech, off road
add(ching(), wt(102), .45)
add(rumble(2.2, 60, 110, .5), wt(103), .6)
add(screech(3.2), wt(114) - .1, .9)
add(gravel(1.6), wt(123), .9); add(thud(65), wt(126), .7)
# S7 footsteps, bubble, ghost, heartbeat
for k in range(6): add(tick(), 47.1 + k * .2, .5)
add(pop(), wt(131), .6); add(whoosh(.35), wt(136) - .1, .5); add(click(), wt(137) + .2, .7)
t0 = wt(142)
for k in range(5):
    pk = t0 + (.5 + k) / 1.1
    if pk < 52.9: add(thud(52), pk - .05, .7); add(thud(48), pk + .14, .45)
# S8 pen, cross-out, pages, year counter
add(scribble(.75), wt(151) - .25, .8); add(scribble(.3), wt(155) - .1, .7)
for i in range(8): add(whoosh(.25), wt(154) + i * .14, .35)
for k in range(18): add(tick(), wt(154) + k * (wt(156) + .2 - wt(154)) / 18, .3)
# S9 upgrades
add(thud(70), wt(158), .6); add(pop(), wt(160), .5); add(whoosh(.5), wt(161) - .1, .5); add(hum(.9), wt(164) - .1, .5)
for s in [158, 160, 162, 165]: add(click(), wt(s) - .1, .4)
add(pop(), wt(166) - .3, .4)
# S10 drive, counter, tag flip, final
add(rumble(3.5, 48, 52, 1.0), 65.4, .45)
for k in range(16): add(tick(), wt(179) - .2 + k * (wt(180) + .8 - wt(179)) / 16, .3)
add(pop(), wt(196) - .2, .5); add(rumble(1.8, 45, 90, .6), wt(190), .5)
add(whoosh(.4), wt(200) + .05, .5); add(ching(), wt(200) + .3, .7)
out /= np.abs(out).max() + 1e-9
with wave.open('sfx/sfx.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * .9 * 32767).astype(np.int16).tobytes())
print('sfx', round(dur, 1), 's')
