from short import *
import numpy as np,cv2
T=[1.5,20,45,62,71]
R=[]
for t in T:
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H);frame(C.Context(s),t);R.append(cv2.resize(np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[:,:,:3],(360,640),interpolation=3))
cv2.imwrite('sheet.jpg',np.vstack([np.hstack(R[i:i+5]) for i in(0,)]))
