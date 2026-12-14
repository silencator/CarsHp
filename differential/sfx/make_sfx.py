# Synthesised sound effects for the differential video (made from scratch, no samples, no licences).
# Run from the video folder: python sfx/make_sfx.py  -> sfx/sfx.wav, then mix (see README line at the end).
import json, numpy as np, soundfile as sf
SR = 48000; W = json.load(open('words.json')); wt = lambda i: W[i]['s']
dur = W[-1]['e'] + 2.0; out = np.zeros(int(SR * dur)); rng = np.random.default_rng(11)
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(t / a, 1) * np.exp(-t / d)
def lp(x, k): return np.convolve(x, np.ones(k) / k, 'same')
def fade(x, a=.05, b=.1): n = len(x); e = np.ones(n); ia, ib = int(a*SR), int(b*SR); e[:ia] = np.linspace(0,1,ia); e[n-ib:] = np.linspace(1,0,ib); return x*e
def whoosh(l=.7):
    n = int(SR*l); t = np.arange(n)/SR; x = rng.standard_normal(n); x = lp(x, 6) - lp(x, 60); return x*np.sin(np.pi*t/l)**2*.5
def pop():
    n = int(SR*.12); t = np.arange(n)/SR; f = 900*np.exp(-t*30)+380; return np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,.002,.03)
def ching():
    n = int(SR*1.0); t = np.arange(n)/SR; x = sum(a*np.sin(2*np.pi*f*t) for f,a in [(2093,1),(2637,.7),(3136,.5)]); return x*env(n,.002,.22)*.3
def thud():
    n = int(SR*.4); t = np.arange(n)/SR; return (np.sin(2*np.pi*62*t)+.3*lp(rng.standard_normal(n),20))*env(n,.003,.09)
def tick():
    n = int(SR*.05); return lp(rng.standard_normal(n),2)*env(n,.0005,.006)*.8
def click():
    n = int(SR*.1); t = np.arange(n)/SR; return (np.sin(2*np.pi*1400*t)*.5+lp(rng.standard_normal(n),3))*env(n,.0005,.015)*.7
def crack():
    n = int(SR*.5); x = lp(rng.standard_normal(n),2)*env(n,.0005,.05); x += .5*thud()[:n] if len(thud())>=n else 0; return x
def engine(l, f0=38, f1=38, g=1):
    n = int(SR*l); t = np.arange(n)/SR; f = np.linspace(f0, f1, n); ph = 2*np.pi*np.cumsum(f)/SR
    x = np.sign(np.sin(ph))*.3 + np.sin(2*ph)*.4 + lp(rng.standard_normal(n), 40)*.6; return fade(lp(x, 30)*g, .2, .3)
def screech(l=.8, f=1500):
    n = int(SR*l); t = np.arange(n)/SR; x = np.sin(2*np.pi*(f + 60*np.sin(2*np.pi*13*t))*t)*.4 + (lp(rng.standard_normal(n),3)-lp(rng.standard_normal(n),12))*.3
    return fade(x, .03, .3)*.5
def whir(l, f=220):
    n = int(SR*l); t = np.arange(n)/SR; x = np.sin(2*np.pi*f*t)*.3 + np.sign(np.sin(2*np.pi*f/10*t))*.05; x *= .6+.4*np.sin(2*np.pi*f/10*t)**2; return fade(lp(x,8), .3, .3)*.5
def spin(l):
    n = int(SR*l); t = np.arange(n)/SR; f = 300 + 250*np.minimum(t/.6,1); ph = 2*np.pi*np.cumsum(f)/SR
    x = np.sin(ph)*.25 + (lp(rng.standard_normal(n),4)-lp(rng.standard_normal(n),30))*.5*(.7+.3*np.sin(2*np.pi*18*t)); return fade(x, .15, .25)*.6
def add(x, t, g):
    i = int(t*SR); x = x[: len(out)-i]; out[i:i+len(x)] += x*g
TR = [5.25, 9.75, wt(57)+.45, wt(84)-.3, wt(147)-.15]
for c in TR: add(whoosh(.9), c-.05, .9)
add(whoosh(1.2), TR[2]-.15, .6)                              # zoom into the box
add(engine(5.6, 40, 44, .5), 0, 1)                           # engine already running at frame 1
add(crack(), wt(12)-.03, 1.1); add(thud(), wt(12), .7)
add(screech(1.3, 1300), 6.3, .25)                            # tyres in the U-turn
add(pop(), wt(22)-.02, .9)
add(click(), wt(25), 1.1)                                    # padlock
add(screech(.9, 1700), wt(33)-.1, .7)                        # skid
for i in [46, 49]: add(pop(), wt(i)-.17, .7)
add(tick(), wt(47)-.1, .8); add(tick(), wt(49)+.35, .8)
add(pop(), wt(53)-.05, .9); add(tick(), wt(57), .6)
add(whir(wt(84)-.3-wt(64), 210), wt(64), .6)                 # gears turning
add(pop(), wt(70), .7); add(pop(), wt(75), .6); add(ching(), wt(82)-.1, .8)
add(whoosh(.5), wt(105)-.4, .5)                              # ice slides in
add(spin(wt(143)+.1-(wt(111)-.2)), wt(111)-.2, .7)           # wheel spinning on ice
add(thud(), wt(128), .9)
add(click(), wt(143)+.05, 1.2); add(thud(), wt(143)+.07, .4) # brake clamps
add(engine(1.8, 40, 70, .6), wt(146)+.1, 1)                  # drives off
add(pop(), wt(150), .7); add(pop(), wt(155), .8)
out /= np.abs(out).max()+1e-9
sf.write('sfx/sfx.wav', (out*.9).astype(np.float32), SR)
# mix: voice at -14 LUFS, SFX about -21 dB under it
