# Transcribes voice.wav line by line and prints any line that sounds different from the script.
import sherpa_onnx,soundfile as sf,glob,numpy as np,json,os,re,difflib
from scipy.signal import resample_poly
from voices import clean
d=(glob.glob('asr/sherpa-onnx-whisper-base.en')+glob.glob('../asr/sherpa-onnx-whisper-base.en'))[0]
R=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'/base.en-encoder.int8.onnx',decoder=d+'/base.en-decoder.int8.onnx',tokens=d+'/base.en-tokens.txt',num_threads=2)
def hear(a):
    a=resample_poly(a,2,3);a=np.concatenate([np.zeros(4000),a,np.zeros(8000)]).astype('f4');s=R.create_stream();s.accept_waveform(16000,a);R.decode_stream(s);return s.result.text.strip()
if __name__=='__main__':
    v,sr=sf.read('voice.wav');L=[]
    if os.path.exists('long.json'):
        from stories import STORIES
        for st,(title,_,_,rows) in zip(json.load(open('long.json')),STORIES):
            L+=[(clean(w),a,b) for (a,b),(w,_,_) in zip(st['rows'],rows)]
    else:L=json.load(open('cues.json'))
    n=lambda s:re.sub(r'[^a-z ]','',s.lower().replace('-',' ')).split();bad=0
    for w,a,b in L:
        h=hear(v[max(0,int((a-.1)*sr)):int((b+.15)*sr)]);q=difflib.SequenceMatcher(None,n(w),n(h)).ratio()
        if q<.86:bad+=1;print(f'{a:7.1f}  {q:.2f}  {w}\n              heard: {h}')
    print(len(L),'lines,',bad,'to check')
