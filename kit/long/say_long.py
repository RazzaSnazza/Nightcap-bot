import numpy as np,soundfile as sf,json
from voices import speak,room
from stories import STORIES
sr=24000
t=1.2;out=[np.zeros(int(sr*t),'f4')];C=[]
for i,(title,bg,_,L) in enumerate(STORIES):
    st=t;rows=[];who=[]
    def add(s,g):
        global t
        mk=[];a=speak(s,mk);who.extend((w,t+x,t+y) for w,x,y in mk if w!='story')
        r=(t,t+len(a)/sr);out.extend([a,np.zeros(int(sr*g),'f4')]);t+=len(a)/sr+int(sr*g)/sr;return r
    ti=None
    if title:
        out.append(np.zeros(sr,'f4'));t+=1;ti=add(title+'.',2.2)
    for s,g,_c in L:rows.append(add(s,g*1.12))
    C.append(dict(start=st,title=ti,rows=rows,who=who,end=t));print(title,round(st),round(t),flush=True)
sf.write('voice.wav',room(np.concatenate(out)),sr);json.dump(C,open('long.json','w'));print('total',t)
