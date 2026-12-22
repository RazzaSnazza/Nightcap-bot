import subprocess,os,sys
from multiprocessing import Pool
from cast import *
F=30;DUR=TM[-1]['end']+5.5;TOT=int(DUR*F);STEP=20*F
def job(k):
    out=f'p{k:03}.mp4'
    if os.path.exists(out):return
    tmp=f'p{k:03}.tmp.mp4'
    p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgra -s {W}x{H} -r {F} -i - -c:v libx264 -preset veryfast -crf 22 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709 -threads 1 {tmp}'.split(),stdin=subprocess.PIPE)
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H)
    for i in range(k*STEP,min(TOT,(k+1)*STEP)):
        frame(C.Context(s),i/F);s.flush();p.stdin.write(s.get_data())
    p.stdin.close();assert p.wait()==0;os.rename(tmp,out);print(out,flush=True)
if __name__=='__main__':
    n=-(-TOT//STEP)
    with Pool(2) as p:p.map(job,range(n),chunksize=1)
    open('l.txt','w').write(''.join(f"file 'p{i:03}.mp4'\n" for i in range(n)));print('done',flush=True)
