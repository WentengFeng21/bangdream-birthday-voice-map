import json, os, subprocess, sys, time
import numpy as np
from PIL import Image
BASE=os.getcwd()
FF=subprocess.check_output([BASE+'/.venv/bin/python','-c','import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())'],text=True).strip()
def prep(bv, rawdir='media/raw_extra'):
    d=f'media/frames/{bv}'
    src=f'{rawdir}/{bv}.mp4'
    if not os.path.isdir(d) or len(os.listdir(d))<5:
        os.makedirs(d,exist_ok=True)
        subprocess.run([FF,'-hide_banner','-loglevel','error','-i',src,'-vf','fps=2','-q:v','3','-y',f'{d}/f_%03d.jpg'],check=True)
    fs=sorted(os.listdir(d))
    small=[np.asarray(Image.open(f'{d}/{f}').convert('L').resize((64,48)),dtype=np.float32) for f in fs]
    diffs=[0.0]+[float(np.abs(small[i]-small[i-1]).mean()) for i in range(1,len(fs))]
    bounds=[0]
    for i in range(len(fs)):
        lo=max(0,i-2); hi=min(len(fs),i+3)
        if diffs[i]>=12 and diffs[i]==max(diffs[lo:hi]) and i-bounds[-1]>=3:
            bounds.append(i)
    segs=[]
    for k,b in enumerate(bounds):
        e=(bounds[k+1]-1) if k+1<len(bounds) else len(fs)-1
        segs.append((b,e))
    sl=[{'idx':k+1,'b':b,'e':e,'frame':fs[e],'frame_alt':fs[max(b,e-2)]} for k,(b,e) in enumerate(segs) if e-b>=2]
    json.dump(sl,open(f'data/slides_{bv}.json','w'),ensure_ascii=False,indent=1)
    print(bv,len(fs),'frames',len(sl),'segments',flush=True)
if __name__=='__main__':
    for bv in sys.argv[1:]:
        prep(bv)
