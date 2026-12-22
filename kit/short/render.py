import subprocess,os
from multiprocessing import Pool
from short import *
F=30
def job(x):
    i,(n,a,b)=x;fa,fb=round(a*F),round(b*F);tmp=f's{i:02}.tmp.mp4'
    p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgra -s {W}x{H} -r {F} -i - -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709 -threads 1 {tmp}'.split(),stdin=subprocess.PIPE)
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H)
    for k in range(fa,fb):
        c=C.Context(s);frame(c,max(k/F,a+1e-4));s.flush();p.stdin.write(s.get_data())
    p.stdin.close();assert p.wait()==0;os.rename(tmp,f's{i:02}.mp4')
if __name__=='__main__':
    with Pool(2) as p:p.map(job,sorted(enumerate(S),key=lambda x:x[1][1]-x[1][2]),chunksize=1)
    open('l.txt','w').write(''.join(f"file 's{i:02}.mp4'\n" for i in range(len(S))))
