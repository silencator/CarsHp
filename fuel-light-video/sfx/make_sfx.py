# Synthesised sound effects for "Empty isn't empty" (made from scratch: no samples, no licence needed).
# Run from the video folder:  python sfx/make_sfx.py   then   bash ../tools/mix.sh
import json, numpy as np, soundfile as sf, os
SR = 48000; W = json.load(open('words.json')); wt = lambda i: W[i]['s']
dur = W[-1]['e'] + 2.0; out = np.zeros(int(SR * dur)); rng = np.random.default_rng(11)
def T(l): n = int(SR * l); return n, np.arange(n) / SR
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(t / a, 1) * np.exp(-t / d)
def lp(x, k): return np.convolve(x, np.ones(k) / k, 'same')
def fade(t, l, a=.05, b=.1): return np.minimum(t / a, 1) * np.clip((l - t) / b, 0, 1)
def whoosh(l=.7):
    n, t = T(l); x = rng.standard_normal(n); return (lp(x, 6) - lp(x, 60)) * np.sin(np.pi * t / l) ** 2 * .5
def pop():
    n, t = T(.12); f = 900 * np.exp(-t * 30) + 380; return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .03)
def ching():
    n, t = T(1.0); return sum(a * np.sin(2 * np.pi * f * t) for f, a in [(2093, 1), (2637, .7), (3136, .5), (4186, .3)]) * env(n, .002, .22) * .35
def ding():  # dashboard warning chime
    n, t = T(1.2); return (np.sin(2 * np.pi * 988 * t) + .4 * np.sin(2 * np.pi * 1976 * t)) * env(n, .003, .35) * .5
def thud(f=70, d=.08):
    n, t = T(.35); return (np.sin(2 * np.pi * f * t) + .3 * lp(rng.standard_normal(n), 20)) * env(n, .003, d)
def tick():
    n, t = T(.05); return lp(rng.standard_normal(n), 2) * env(n, .0005, .006) * .8
def click():
    n, t = T(.08); return (np.sin(2 * np.pi * 1600 * t) * .5 + lp(rng.standard_normal(n), 3)) * env(n, .0005, .012) * .6
def scribble(l, rate=7):
    n, t = T(l); x = lp(rng.standard_normal(n), 3) - lp(rng.standard_normal(n), 40)
    return x * (.5 + .5 * np.abs(np.sin(2 * np.pi * rate * t))) * fade(t, l) * .35
def motor(l, f0=300, g=.18):
    n, t = T(l); f = f0 + 12 * np.sin(2 * np.pi * 4 * t)
    x = sum(a * np.sin(2 * np.pi * np.cumsum(f * k) / SR) for k, a in [(1, 1), (2, .45), (3, .2)]) + .2 * lp(rng.standard_normal(n), 3)
    return x * fade(t, l, .15, .25) * g
def riser(l):
    n, t = T(l); f = 220 * 2 ** (t / l * 1.5); return np.sin(2 * np.pi * np.cumsum(f) / SR) * (t / l) ** 1.5 * fade(t, l, .01, .1) * .25
def rumble(l, g=.25):  # tyre / road noise bed
    n, t = T(l); x = lp(rng.standard_normal(n), 120); x /= np.abs(x).max() + 1e-9
    return x * (1 + .2 * np.sin(2 * np.pi * 1.3 * t)) * fade(t, l, .3, .6) * g
def blip():  # bubble
    n, t = T(.09); f = 500 + 1400 * t / .09; return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .003, .025) * .45
def gurgle(l):
    n, t = T(l); x = lp(rng.standard_normal(n), 25) - lp(rng.standard_normal(n), 200)
    return x * (.3 + .7 * np.abs(np.sin(2 * np.pi * 9 * t)) ** 3) * fade(t, l, .05, .2) * 1.2
def sizzle(l):
    n, t = T(l); x = rng.standard_normal(n) - lp(rng.standard_normal(n), 4); x = x * .15
    for k in range(int(l * 30)): i = rng.integers(0, n - 400); x[i:i + 400] += (rng.standard_normal(400) * np.exp(-np.arange(400) / 60)) * .6
    return x * fade(t, l, .2, .3) * .5
def add(x, t, g):
    i = int(t * SR); x = x[: len(out) - i]; out[i:i + len(x)] += x * g

# S1-S2: road bed, warning chime, numbers
add(rumble(9.6), 0, .5)
add(ding(), wt(5) - .05, 1); add(ding(), wt(5) + .4, .6)
add(whoosh(.5), wt(7) - .1, .3)                       # cluster screen switches
for i in [15, 17, 28]: add(pop(), wt(i) - .02, .8)
for k in range(8): add(tick(), wt(15) - .1 + k * .055, .35)
for k in range(10): add(tick(), wt(27) + k * .06, .35)
add(pop(), wt(21) - .05, .6); add(click(), wt(25), .7)
# transitions
for t0 in [6.1, 9.45, 17.55, 22.15, 29.3, 32.0, 43.2, 51.95]: add(whoosh(.8), t0 - .05, .9)
# S3: polygraph pens (calm, frantic on "lying", flat on "No"), mystery card
add(scribble(wt(32) - 9.6), 9.6, .35); add(scribble(wt(36) - wt(32) + .2, 14), wt(32) - .1, 1.0); add(scribble(17.5 - wt(43)), wt(43), .3)
add(pop(), wt(47), .7)
# S4: scanner sweep, two cross-outs, heartbeat on "living"
add(riser(.9), wt(52) - .25, .8)
for i in [54, 57]: add(scribble(.25, 20), wt(i) + .3, .8)
for k in range(3): b = wt(59) + (k + .25) / 1.2; add(thud(55, .06), b, .9); add(thud(55, .05), b + .16, .5)
# S5: pump lowers, fuel floods, cooling
add(thud(80, .07), wt(67) + .45, .9)
for k in range(14): add(blip(), wt(71) + k * .11 + rng.random() * .05, .6)
add(gurgle(1.0), wt(71) - .1, .6)
add(pop(), wt(81) - .1, .5)
# S6: pump motor whir
add(motor(2.8, 330, .16), 29.3, 1)
# S7: heat rising, air sucked in, cooking
add(riser(.6), wt(103) - .25, .7)
add(gurgle(1.2), wt(109) - .1, .9)
add(riser(.9), wt(112), .9)
add(sizzle(1.6), wt(116) - .2, 1)
# S8: lift motor, receipt printer, checks, cha-ching, jack, bolts, tank down
add(motor(1.3, 140, .2), wt(119) - .1, 1)
for k in range(22): add(tick(), wt(124) - .2 + k * .07, .3)
for s in [wt(126), wt(129), wt(137) + .2]: add(pop(), s, .55)
add(ching(), wt(130), 1)
add(motor(.9, 180, .15), wt(131), 1)
for i in range(4): s = wt(135) + i * .1; add(click(), s, .8); add(tick(), s + .62, .6)
add(motor(1.2, 160, .12), wt(137) - .1, 1); add(thud(65, .09), wt(137) + 1.1, .9)
# S9: car rolls in, stops; lamp switches off
add(rumble(1.9, .3), 51.95, 1)
add(click(), wt(148), 1); add(pop(), wt(148) + .05, .5)

out /= np.abs(out).max() + 1e-9
os.makedirs('sfx', exist_ok=True); sf.write('sfx/sfx.wav', (out * .9).astype(np.float32), SR)
print('sfx/sfx.wav', round(dur, 2), 's')
