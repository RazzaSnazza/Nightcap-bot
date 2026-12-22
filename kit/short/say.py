# Narration for a short video. Mark speech with the speaker's name: {pip:Don't worry,} said Pip.
import numpy as np,soundfile as sf,json
from voices import speak,room,clean,SR
L=[("Little Pip had a very big scarf.",.6),
("{pip:Small paws, big heart!} he liked to say.",.8),
("{olive:Hoo-hoo! I'm here for you,} said Olive.",1.0)]
t=.9;out=[np.zeros(int(SR*t),'f4')];cues=[];who=[]
for s,g in L:
    mk=[];a=speak(s,mk);cues.append([clean(s),round(t,2),round(t+len(a)/SR,2)]);who+=[(w,round(t+x,2),round(t+y,2)) for w,x,y in mk if w!='story']
    out+=[a,np.zeros(int(SR*g),'f4')];t+=len(a)/SR+g
sf.write('voice.wav',room(np.concatenate(out)),SR);json.dump(cues,open('cues.json','w'));json.dump(who,open('who.json','w'))
for c in cues:print(c)
print('total',t)
