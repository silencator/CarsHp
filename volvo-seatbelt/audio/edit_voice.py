# Builds assets/voice.wav from audio/voice_original.mp3 (the ElevenLabs file, voice untouched):
# 1) long pauses are shortened (only silence is removed, nothing is pitch-shifted or re-synthesised),
# 2) the tip ("One tip from Bohlin's design ... he fixed.") is moved to right after "On with one hand.",
#    so the video ends on "...the one it gave away." and loops back into the hook.
import subprocess, numpy as np, soundfile as sf, io
raw = subprocess.run(['ffmpeg','-v','error','-i','audio/voice_original.mp3','-f','wav','-ac','1','-ar','48000','-'],capture_output=True).stdout
x, SR = sf.read(io.BytesIO(raw), dtype='float32')
hop = int(SR*.01); n = len(x)//hop
db = 20*np.log10(np.sqrt(np.array([np.mean(x[i*hop:(i+1)*hop]**2) for i in range(n)]))+1e-9)
quiet = db < -48
# silent spans >= 0.25 s
gaps=[]; i=0
while i<n:
    if quiet[i]:
        j=i
        while j<n and quiet[j]: j+=1
        if (j-i)*0.01>=0.25 and i>0 and j<n: gaps.append((i*0.01,j*0.01))
        i=j
    else: i+=1
def gap_at(t):  # the silent span that contains / is nearest to time t
    return min(gaps, key=lambda g: 0 if g[0]<=t<=g[1] else min(abs(g[0]-t),abs(g[1]-t)))
# chunks = speech between gaps; each chunk keeps 60 ms of its own silence at both ends
bounds=[0.0]+[ (a+b)/2 for a,b in gaps ]+[len(x)/SR]
chunks=[]; prev_end=0.0
for k in range(len(bounds)-1):
    s = 0.0 if k==0 else gaps[k-1][1]-0.06
    e = len(x)/SR if k==len(gaps) else gaps[k][0]+0.06
    chunks.append([s,e])
def chunk_index(t): return next(k for k,(s,e) in enumerate(chunks) if s-0.2<=t<=e+0.2 and (s<=t<=e or True) and s<=t+0.2 and t<=e+0.2)
def ci(t): return min(range(len(chunks)), key=lambda k: 0 if chunks[k][0]<=t<=chunks[k][1] else min(abs(chunks[k][0]-t),abs(chunks[k][1]-t)))
hand = ci(50.6)          # "...On with one hand."
tip0 = ci(95.3); 
order = list(range(len(chunks)))
tip = order[tip0:]       # the tip runs to the end of the file
main = order[:tip0]
order = main[:hand+1] + tip + main[hand+1:]
orig_gap = {k: (gaps[k][1]-gaps[k][0]) if k<len(gaps) else 0 for k in range(len(chunks))}
def newgap(g): return g if g<=0.30 else 0.30+(g-0.30)*0.4
out=[]; fade=int(SR*.008)
for idx,k in enumerate(order):
    s,e = chunks[k]; seg = x[int(s*SR):int(e*SR)].copy()
    seg[:fade]*=np.linspace(0,1,fade); seg[-fade:]*=np.linspace(1,0,fade)
    out.append(seg)
    if idx<len(order)-1:
        nk = order[idx+1]
        g = newgap(orig_gap[k]) if nk==k+1 else 0.45   # around the moved tip: a clear pause
        out.append(np.zeros(max(0,int((g-0.12)*SR)),dtype='float32'))
y=np.concatenate(out)
sf.write('assets/voice.wav', y, SR, subtype='PCM_24')
print('chunks',len(chunks),'gaps',len(gaps),'orig',round(len(x)/SR,2),'new',round(len(y)/SR,2))
