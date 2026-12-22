# Soft looping music under the narration. Reads voice.wav, long.json
import numpy as np,soundfile as sf,json
sr=24000;TM=json.load(open('long.json'));DUR=TM[-1]['end']+5.5;n=int(sr*DUR)
f=lambda m:440*2**((m-69)/12);d=6.5
ch=[(48,55,60,64),(45,52,57,60),(41,53,57,60),(43,50,55,59),(48,55,60,64),(40,52,55,59),(41,48,57,60),(43,50,55,62)]
N=int(sr*d*len(ch));M=np.zeros((N,2),'f4')
def add(at,w,pan):
    i=(int(at*sr)+np.arange(len(w)))%N;np.add.at(M,(i,0),w*(1-pan));np.add.at(M,(i,1),w*pan)
for i,c in enumerate(ch):
    u=np.arange(int(sr*(d+2.4)))/sr;e=np.clip(u/2.2,0,1)*np.clip((d+2.4-u)/2.4,0,1);e=e*e*(3-2*e)
    for j,m in enumerate(c):add(i*d,.05*e*(np.sin(2*np.pi*f(m)*u)+.3*np.sin(2*np.pi*f(m)*1.002*u)+.12*np.sin(4*np.pi*f(m)*u)),.3+.13*j)
    u=np.arange(int(sr*4))/sr
    for j,k in enumerate((2,3,1,3)):
        m=c[k]+12
        if (i+j)%3==2:continue
        w=(np.sin(2*np.pi*f(m)*u)+.3*np.sin(4*np.pi*f(m)*u)*np.exp(-u*3))*np.exp(-u*1.7)*np.clip(u/.008,0,1)*.05
        add(i*d+j*d/4,w,.3+.13*j);add(i*d+j*d/4+.45,w*.3,.7-.13*j)
mu=np.tile(M,(n//N+1,1))[:n]
v,_=sf.read('voice.wav',dtype='float32');V=np.zeros(n,'f4');V[:min(n,len(v))]=v[:n]
t=np.arange(n)/sr;g=np.clip(t/2,0,1)*np.clip((DUR-t)/6,0,1)
o=(mu*.62*(1-.25*np.clip((t-60)/500,0,1))[:,None]+V[:,None])*g[:,None];sf.write('mix.wav',(o/max(1,abs(o).max()*1.02)).astype('f4'),sr)
