import numpy as np,soundfile as sf,json
from kokoro_onnx import Kokoro
k=Kokoro('k.onnx','v.bin')
L=[("Every night, Mara lit the lighthouse.",.35),
("And every night, far out at sea, another light blinked back.",.8),
("There was nothing on the map. No island. No ship.",.3),
("Just that light, copying hers.",.8),
("So one night, she tried something new. Three short flashes.",.3),
("Hello.",.9),
("The sea went still.",.5),
("Then, three flashes. Hello.",.9),
("She asked, who are you?",.6),
("The answer took until dawn.",.4),
("The lighthouse keeper.",.8),
("Mara laughed. So am I. What's your name?",.7),
("A long, dark pause. Then, letter by letter...",.5),
("M.",.55),("A.",.55),("R.",.55),("A.",1.1),
("Her hand froze on the switch. The light kept flashing.",.6),
("Don't be scared. I'm you, forty years from now.",.5),
("I only came to say, you were never alone out here.",1.0),
("Mara smiled, and turned her lamp down low.",.5),
("And for the first time, the other light said goodnight first.",1.0)]
t=.9;out=[np.zeros(int(24000*t),'f4')];cues=[]
for s,g in L:
    a,sr=k.create(s,voice='bm_george',speed=.93,lang='en-gb')
    i=np.where(abs(a)>.01)[0];a=a[max(0,i[0]-400):i[-1]+1500]
    cues.append([s,round(t,2),round(t+len(a)/sr,2)]);out+=[a,np.zeros(int(sr*g),'f4')];t+=len(a)/sr+g
sf.write('voice.wav',np.concatenate(out),24000);json.dump(cues,open('cues.json','w'))
for c in cues:print(c)
print(t)
