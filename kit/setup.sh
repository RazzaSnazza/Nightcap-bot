#!/bin/bash
# Run inside the work folder, after saving each kit file there without its .txt ending
set -e
pip install -q --break-system-packages kokoro-onnx soundfile scipy cairocffi cairosvg opencv-python-headless fonttools brotli sherpa-onnx
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -f k.onnx ] || curl -sSL --fail -o k.onnx $B/kokoro-v1.0.int8.onnx
[ -f v.bin ] || curl -sSL --fail -o v.bin $B/voices-v1.0.bin
mkdir -p f ~/.fonts; (cd f && npm pack @fontsource/baloo-2 --silent && tar xf *.tgz)
python3 - <<'P'
from fontTools.ttLib import TTFont
import os
for w in (700,800):
    f=TTFont(f'f/package/files/baloo-2-latin-{w}-normal.woff2');f.flavor=None
    for n in f['name'].names:
        if n.nameID in(1,16):n.string=f'BalooV{w}'
        if n.nameID in(2,17):n.string='Regular'
        if n.nameID==4:n.string=f'BalooV{w}'
    f['OS/2'].usWeightClass=400;f.save(os.path.expanduser(f'~/.fonts/BalooV{w}.ttf'))
P
fc-cache -f
[ -d asr ] || (mkdir asr && cd asr && curl -sSL --fail -o a.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-base.en.tar.bz2 && tar xjf a.tar.bz2 --no-same-owner && rm a.tar.bz2)
