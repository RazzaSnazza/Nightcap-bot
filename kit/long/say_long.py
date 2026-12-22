import numpy as np,soundfile as sf,json
from kokoro_onnx import Kokoro
from stories import STORIES
k=Kokoro('k.onnx','v.bin');sr=24000;SPEED=.84
t=1.2;out=[np.zeros(int(sr*t),'f4')];C=[]
for i,(title,bg,_,L) in enumerate(STORIES):
    st=t;rows=[]
    def add(s,g):
        global t
        a,_=k.create(s,voice='bm_george',speed=SPEED,lang='en-gb');q=np.where(abs(a)>.01)[0];a=a[max(0,q[0]-400):q[-1]+1800]
        r=(t,t+len(a)/sr);out.extend([a,np.zeros(int(sr*g),'f4')]);t+=len(a)/sr+int(sr*g)/sr;return r
    ti=None
    if title:
        out.append(np.zeros(sr,'f4'));t+=1;ti=add(title+'.',2.2)
    for s,g,_c in L:rows.append(add(s,g*1.12))
    C.append(dict(start=st,title=ti,rows=rows,end=t));print(title,round(st),round(t),flush=True)
sf.write('voice.wav',np.concatenate(out),sr);json.dump(C,open('long.json','w'));print('total',t)
