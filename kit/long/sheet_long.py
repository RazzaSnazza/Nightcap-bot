import sys
from cast import *
import numpy as np,cv2
R=[]
def pick():
    for i,s in enumerate(TM):
        n=len(s['rows'])
        for q in ((.3,.95) if i in(0,) else (.12,.45,.75,.97)):
            r=s['rows'][min(n-1,int(q*n))];yield r[1]-.05
for t in (list(map(float,sys.argv[1:])) or pick()):
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H);frame(C.Context(s),t);R.append(cv2.resize(np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3],(480,270),interpolation=3))
while len(R)%4:R.append(R[0]*0)
cv2.imwrite('sheet.jpg',np.vstack([np.hstack(R[i:i+4]) for i in range(0,len(R),4)]))
