import numpy as np,soundfile as sf
from short import DUR
from scipy.signal import butter,sosfilt,resample_poly
sr=48000;n=int(sr*DUR);t=np.arange(n)/sr;rng=np.random.default_rng(3)
v,_=sf.read('voice.wav');v=resample_poly(v,2,1);V=np.zeros(n);V[:min(n,len(v))]=v[:n]
f=lambda m:440*2**((m-69)/12)
mu=np.zeros((n,2));ch=[(45,57,60,64),(41,57,60,65),(48,55,60,64),(43,55,59,62)];d=5.2
for i in range(int(DUR/d)+1):
    a=i*d;e=np.clip((t-a)/1.6,0,1)*np.clip((a+d+1.4-t)/1.8,0,1);c=ch[i%4]
    for j,m in enumerate(c):
        w=np.sin(2*np.pi*f(m)*t)+.35*np.sin(2*np.pi*f(m)*1.003*t)+.15*np.sin(4*np.pi*f(m)*t);p=.3+.13*j
        mu+=(.05*e*w)[:,None]*[1-p,p]
def bell(at,m,g,pan=.5,dec=1.3):
    i=int(at*sr)
    if i>=n:return
    u=t[:min(n-i,int(sr*4))];w=(np.sin(2*np.pi*f(m)*u)+.4*np.sin(2*np.pi*f(m)*2.76*u)*np.exp(-u*5))*np.exp(-u/dec*2.2)*np.clip(u/.004,0,1)*g
    for k,(dl,gg) in enumerate(((0,1),(.31,.35),(.62,.15))):
        q=i+int(dl*sr);x=w[:max(0,n-q)];mu[q:q+len(x)]+=x[:,None]*gg*np.array([1-pan,pan]) if k%2==0 else x[:,None]*gg*np.array([pan,1-pan])
for i in range(int(DUR/d)+1):
    for j,o in enumerate((12,24,19,24)):
        c=ch[i%4];bell(i*d+j*1.3,c[(j*2+1)%4]+12,.045,.3+.13*j)
for a in(12.35,13.35,18.05,18.5,18.95,26.6,27.1,27.6,28.1,35.4,35.85,36.3,36.75):bell(a,81,.07,.7,.7)
for a in(5.9,6.6,7.3,12.85,13.85,23.55,24.05,24.55,31.4,32.1,32.8,47.2,48.7,49.2,49.7,50.2,64.6,65.2,65.8):bell(a,88,.07,.3,.7)
for a,m in zip((41.42,42.67,43.88,45.13),(76,79,83,84)):bell(a,m,.13)
no=sosfilt(butter(2,[120,900],'band',fs=sr,output='sos'),rng.standard_normal((n,2)),axis=0)
mu+=no*(.05+.035*np.sin(2*np.pi*t/7.3))[:,None]
fade=np.clip(t/.3,0,1)*np.clip((DUR-t)/1.6,0,1)
out=(mu*.85+V[:,None]*1.0)*fade[:,None];sf.write('mix.wav',out/max(1,abs(out).max()*1.02),sr)
