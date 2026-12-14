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
def bloop():
    n = int(SR * .18); t = np.arange(n) / SR; f = 300 + 500 * np.exp(-t * 25)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .003, .05) * .8
def ching():
    n = int(SR * 1.0); t = np.arange(n) / SR
    return sum(a * np.sin(2 * np.pi * f * t) for f, a in [(2093, 1), (2637, .7), (3136, .5), (4186, .3)]) * env(n, .002, .22) * .35
def thud():
    n = int(SR * .35); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 70 * t) + .3 * lp(rng.standard_normal(n), 20)) * env(n, .003, .08)
def slam():
    n = int(SR * .4); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 95 * t) * .9 + .6 * lp(rng.standard_normal(n), 4) * np.exp(-t / .02)) * env(n, .001, .09)
def tick():
    n = int(SR * .05); return lp(rng.standard_normal(n), 2) * env(n, .0005, .006) * .8
def click():
    n = int(SR * .08); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1600 * t) * .5 + lp(rng.standard_normal(n), 3)) * env(n, .0005, .012) * .6
def scribble(l):
    n = int(SR * l); t = np.arange(n) / SR; x = lp(rng.standard_normal(n), 3) - lp(rng.standard_normal(n), 30)
    return x * (.5 + .5 * np.abs(np.sin(2 * np.pi * 7 * t))) * np.minimum(t / .05, 1) * np.minimum((l - t) / .05, 1) * .35
def roll(l):  # paint roller: soft sticky noise
    n = int(SR * l); t = np.arange(n) / SR; x = lp(rng.standard_normal(n), 14) - lp(rng.standard_normal(n), 80)
    return x * (.6 + .4 * np.sin(2 * np.pi * 9 * t) ** 2) * np.minimum(t / .1, 1) * np.minimum((l - t) / .15, 1) * .9
def pourn(l):
    n = int(SR * l); t = np.arange(n) / SR; x = lp(rng.standard_normal(n), 10) - lp(rng.standard_normal(n), 120)
    return x * (.7 + .3 * np.sin(2 * np.pi * 13 * t)) * np.minimum(t / .1, 1) * np.minimum((l - t) / .2, 1)
def crackle(l):
    n = int(SR * l); x = np.zeros(n)
    for k in range(int(l * 60)):
        i = rng.integers(0, n - 800); x[i:i + 800] += lp(rng.standard_normal(800), 2) * np.exp(-np.arange(800) / 120) * rng.uniform(.3, 1)
    return x * .5
def engine(l, f0, f1, a=.5):  # low rumble that can rev from f0 to f1 Hz (firing frequency)
    n = int(SR * l); t = np.arange(n) / SR; f = f0 + (f1 - f0) * (t / l) ** 1.4
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sign(np.sin(ph)) * .4 + np.sin(ph) + .5 * np.sin(2 * ph) + .25 * np.sin(3 * ph) + .3 * lp(rng.standard_normal(n), 30)
    return lp(x, 12) * np.minimum(t / .08, 1) * np.minimum((l - t) / .25, 1) * a
def riser(l):
    n = int(SR * l); t = np.arange(n) / SR; f = 220 * 2 ** (t / l * 1.5)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * (t / l) ** 1.5 * np.minimum((l - t) / .1, 1) * .25
def hum(l):
    n = int(SR * l); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 110 * t) + .5 * np.sin(2 * np.pi * 220 * t)) * np.minimum(t / .1, 1) * np.exp(-t / .5) * .3
def add(x, t, g):
    i = int(max(0, t) * SR); x = x[: len(out) - i]; out[i:i + len(x)] += x * g
def steps(t0, l, g=.35):
    k = 0
    while k * .2 < l: add(thud()[: int(SR * .12)], t0 + k * .2, g * .5); add(tick(), t0 + k * .2, g); k += 1
# camera moves
for c in [7.45, 12.4, 18.4, 27.25, 34.15, 39.45, 46.55, 52.05, 61.15]: add(whoosh(.8), c - .05, .9)
# S1: engine under the opening, fan, stamp, roundel, crossed icons
add(engine(7.6, 38, 44, .55), 0, 1)
add(whoosh(.4), wt(2) - .15, .5); add(slam(), wt(6) - .02, .8); add(pop(), wt(10), .6)
for k in range(6): add(tick(), wt(10) + k * .08, .35)
add(pop(), wt(12), .5); add(pop(), wt(14), .5); add(scribble(.3), wt(13) + .05, .7); add(scribble(.3), wt(16) + .05, .7)
# S2: lid, label, drips
add(click(), wt(20) - .1, .9); add(whoosh(.5), wt(20) - .05, .4); add(pop(), wt(24), .45); add(pop(), wt(25), .45)
for i in range(3): add(bloop(), wt(26) - .1 + i * .15, .6)
# S3: bubble, footsteps, two "no"s, flag rises
add(pop(), wt(29), .6); for_ = [steps(wt(35) - .5, .6), steps(wt(38) - .5, .6)]
add(pop(), wt(37), .6); add(pop(), wt(40), .6); add(riser(.6), wt(41) - .3, .6); add(whoosh(.5), wt(41) - .1, .5)
# S4: year roll, engines rev, paint sweeps, question
for k in range(12): add(tick(), wt(44) - .05 + k * .065, .35)
add(engine(3.0, 22, 36, .4), wt(48) - .3, 1); add(engine(4.0, 36, 34, .3), wt(48) + 2.6, 1)
for tt in [wt(52) - .3, wt(55) - .3, wt(58) - .2]: add(roll(.5), tt, .7); add(pop(), tt + .45, .4)
add(bloop(), wt(57), .6)
# S5: peel, fly, splat, footsteps, spotlight, flashes
add(pop(), wt(63) - .05, .7); add(roll(.55), wt(65) - .1, .6); add(whoosh(.3), wt(68) - .15, .5)
add(whoosh(.8), wt(69) - .2, .7); add(slam(), wt(69) + .5, .6)
for i in range(4): add(bloop(), wt(69) + .55 + i * .06, .3)
steps(wt(74) - .1, .9); add(hum(.8), wt(77) - .1, .5)
for i in range(3): add(click(), wt(79) - .1 + i * .22, .9)
# S6: grid fills, the flip
f0, f1 = wt(82) - .1, wt(88)
for k in range(97): add(tick(), f0 + k / 97 * (f1 - f0), .25)
add(whoosh(.4), wt(90) - .1, .6); add(ching(), wt(90) + .15, .6)
# S7: year roll, trophy lands, war crackle, paper, idea
for k in range(10): add(tick(), wt(91) - .05 + k * .07, .3)
add(thud(), wt(93) + .2, .7); add(scribble(.4), wt(96), .25)
steps(wt(99) - .6, .7); add(crackle(wt(106) - wt(102) + .1), wt(102) - .05, .6)
add(pop(), wt(105) - .1, .6); add(scribble(.35), wt(105) + .25, .7); add(pop(), wt(110) - .1, .7)
# S8: roller, stripes, engine, flag, trophy, confetti
add(roll(wt(117) + .15 - wt(112)), wt(112) - .05, .9); add(whoosh(.45), wt(119) - .2, .6)
add(engine(1.8, 30, 70, .55), wt(121) - .2, 1); add(whoosh(.3), wt(121) - .1, .4)
add(thud(), wt(123) + .2, .7); add(ching(), wt(124), .7)
for i in range(6): add(pop(), wt(124) + .05 + i * .06, .25)
# S9: pages, cans, coins, gavel slams, sold
for p in range(4): add(scribble(.12), wt(125) - .05 + p * .14, .6)
for k in range(8): add(tick(), wt(125) - .05 + k * .1, .3)
for i in range(5): add(thud(), wt(128) - .25 + i * .12 + .28, .45)
add(ching(), wt(130), .45)
for tt in [wt(134) - .05, wt(141) + .05, wt(143) + .05, wt(145) + .05]: add(slam(), tt, .9); add(ching(), tt + .05, .35)
add(pop(), wt(139) - .2, .6); add(whoosh(.5), wt(139) - .1, .35); add(whoosh(.4), wt(148) - .1, .4)
# S10: pour, engine leaves, year roll, fan, grab, snap back, payoff
add(pourn(1.2), 61.3, .9)
add(engine(1.6, 30, 85, .6), wt(155) - .3, 1); add(engine(4.8, 85, 60, .35), wt(155) + 1.3, 1)
for k in range(16): add(tick(), wt(155) - .2 + k * .075, .3)
add(whoosh(.4), wt(158) - .1, .5); add(click(), wt(162) + .3, .8); add(scribble(.25), wt(163), .4)
add(whoosh(.3), wt(165) - .1, .6); add(pop(), wt(165) + .1, .7); add(ching(), wt(167) + .25, .8)
out /= np.abs(out).max() + 1e-9
with wave.open('sfx/sfx.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * .9 * 32767).astype(np.int16).tobytes())
print('sfx', round(dur, 1), 's')
