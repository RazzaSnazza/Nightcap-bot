# The cast's voices. Mark speech in a line like this: {pip:Don't worry,} said Pip.   Everything outside brackets is the storyteller.
import numpy as np,re,subprocess
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve
from fractions import Fraction
SR=24000
# name: (voice mix, speed, pitch in semitones, loudness)
CAST={
'story':({'bm_george':.7,'af_nicole':.3},.74,-.3,1.0),
'bot':({'bm_george':.7,'af_nicole':.3},.78,1.2,1.0),
'pip':({'bf_lily':1},.90,3.6,.92),
'olive':({'bf_emma':1},.78,-.6,1.0),
'ember':({'bf_isabella':.7,'af_nicole':.3},.84,2.6,.95),
'mara':({'bf_alice':.6,'bf_emma':.4},.82,0,1.0),
'wisp':({'af_nicole':.6,'bf_emma':.4},.84,1.2,1.0),
'moon':({'bm_lewis':.7,'bm_george':.3},.76,-1.2,1.0),
'hills':({'bm_lewis':1},.72,-3.2,1.0),
'star':({'bf_lily':.5,'bf_isabella':.5},.86,4.6,.9),
}
TAGLINES={'bot':'Beep, boop, time to snooze.','pip':'Small paws, big heart!','olive':"Hoo-hoo! I'm here for you.",'ember':'A little puff is just enough.','mara':'Safe and sound, all around.','wisp':'Soft and slow, off I go.'}
_k=None
def eng():
    global _k
    if _k is None:
        from kokoro_onnx import Kokoro
        _k=Kokoro('k.onnx','v.bin')
    return _k
def clean(s):return re.sub(r'\s+',' ',re.sub(r'\{\w+:([^}]*)\}',r'\1',s)).strip()
def split(s):
    o=[]
    for m in re.finditer(r'\{(\w+):([^}]*)\}|([^{]+)',s):
        w=(m[2] or m[3]).strip()
        if w and re.search(r'\w',w):o.append((m[1] or 'story',w))
    return o
def soft(a):
    a=sosfilt(butter(1,6200,'low',fs=SR,output='sos'),a);lo=sosfilt(butter(1,260,'low',fs=SR,output='sos'),a);return a+.22*lo
GEN=.95   # speak at a natural speed first, then slow it down: speaking slowly adds stray sounds to short phrases
def stretch(a,r):
    p=subprocess.run(['ffmpeg','-loglevel','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={r:.4f}','-f','f32le','-'],input=a.astype('f4').tobytes(),capture_output=True,check=True);return np.frombuffer(p.stdout,'f4').copy()
def part(who,w):
    mix,sp,semi,g=CAST[who];k=eng();st=sum(k.get_voice_style(v)*x for v,x in mix.items());r=2**(semi/12)
    a,_=k.create(w,voice=st.astype('float32'),speed=GEN,lang='en-gb');a=stretch(a,sp/r/GEN)
    q=np.where(abs(a)>.012)[0];a=a[max(0,q[0]-500):q[-1]+1900]
    if abs(semi)>.05:
        f=Fraction(1/r).limit_denominator(60);a=resample_poly(a,f.numerator,f.denominator)
    a=soft(a);act=a[abs(a)>.02];a=a*(.085*g/np.sqrt((act**2).mean()));n=240;a[:n]*=np.linspace(0,1,n);a[-900:]*=np.linspace(1,0,900)
    return a.astype('f4')
def speak(s,marks=None):   # marks collects (who, start, end) in seconds
    P=split(s);o=[]
    for i,(w,x) in enumerate(P):
        if i:o.append(np.zeros(int(SR*(.16 if P[i-1][1][-1] in ',;' else .34)),'f4'))
        a=part(w,x);n=sum(map(len,o));o.append(a)
        if marks is not None:marks.append((w,n/SR,(n+len(a))/SR))
    return np.concatenate(o)
def room(a):   # a touch of cosy room
    n=int(SR*.35);h=np.random.default_rng(1).standard_normal(n)*np.exp(-np.arange(n)/SR*14);h=sosfilt(butter(1,2600,'low',fs=SR,output='sos'),h);h/=np.sqrt((h**2).sum())
    return (a+.07*fftconvolve(a,h)[:len(a)]).astype('f4')
