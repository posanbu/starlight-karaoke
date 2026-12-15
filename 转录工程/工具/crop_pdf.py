"""Crop a source-PDF page. Coordinates use the original 2600-pixel reference scale.
Usage: python3 crop_pdf.py PAGE NAME X Y WIDTH HEIGHT
Requires pdftoppm. Crops are regenerated only as needed.
"""
from pathlib import Path
import subprocess, sys
root=Path(__file__).resolve().parents[2]
p=int(sys.argv[1]);name=sys.argv[2];x,y,w,h=map(int,sys.argv[3:])
assert Path(name).name==name
f=450*842.4/72/2600
out=root/'中间产物'/'临时裁剪';out.mkdir(parents=True,exist_ok=True)
subprocess.run(['pdftoppm','-f',str(p),'-l',str(p),'-r','450','-x',str(round(x*f)),'-y',str(round(y*f)),'-W',str(round(w*f)),'-H',str(round(h*f)),'-png',str(root/'原始资料'/'少女歌剧剧场版总谱-插入歌.pdf'),str(out/name)],check=True)
