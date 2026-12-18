import json, os, sys, time, subprocess
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw
BASE=os.getcwd()
FF=subprocess.check_output([BASE+'/.venv/bin/python','-c','import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())'],text=True).strip()
_ocr=None
def get_ocr():
    global _ocr
    if _ocr is None:
        from rapidocr_onnxruntime import RapidOCR
        _ocr=RapidOCR()
    return _ocr
def frames_for(bv):
    d=f'media/xy_frames/{bv}'
    if not os.path.isdir(d) or len(os.listdir(d))<10:
        os.makedirs(d,exist_ok=True)
        subprocess.run([FF,'-hide_banner','-loglevel','error','-i',f'media/raw_extra/{bv}.mp4','-vf','fps=2','-q:v','3','-y',f'{d}/f_%03d.jpg'],check=True)
    return sorted(os.listdir(d))
def segment(bv):
    d=f'media/xy_frames/{bv}'; fs=sorted(os.listdir(d))
    arr=[np.asarray(Image.open(f'{d}/{f}').convert('L').resize((64,30)),dtype=np.float32) for f in fs]
    diffs=[0.0]+[float(np.abs(arr[i]-arr[i-1]).mean()) for i in range(1,len(arr))]
    bounds=[0]
    for i in range(len(fs)):
        lo=max(0,i-2); hi=min(len(fs),i+3)
        if diffs[i]>=5.0 and diffs[i]==max(diffs[lo:hi]) and i-bounds[-1]>=4:
            bounds.append(i)
    segs=[]
    for k,b in enumerate(bounds):
        e=(bounds[k+1]-1) if k+1<len(bounds) else len(fs)-1
        segs.append((b,e))
    return fs,segs,[round(x,1) for x in diffs]
def ocr_items(p):
    ocr=get_ocr(); res,_=ocr(p); items=[]
    for it in (res or []):
        box,text,score=it[0],it[1],float(it[2]); xs=[pt[0] for pt in box]; ys=[pt[1] for pt in box]
        items.append({'text':text,'score':round(score,3),'x0':round(min(xs)),'x1':round(max(xs)),'y0':round(min(ys)),'y1':round(max(ys))})
    return items
def parse(items, H):
    reg=[it for it in items if it['x1']<=1120 and it['y0']>=int(H*0.42) and it['y1']<=H and it['score']>=0.45]
    reg.sort(key=lambda x:((x['y0']+x['y1'])/2, x['x0']))
    lines=[]
    for f in reg:
        yc=(f['y0']+f['y1'])/2; placed=False
        for ln in lines:
            if abs(yc-ln['yc'])<=20:
                ln['frags'].append(f); ln['yc']=(ln['yc']+yc)/2; placed=True; break
        if not placed: lines.append({'yc':yc,'frags':[f]})
    lines.sort(key=lambda l:l['yc'])
    out=[]
    for ln in lines:
        fr=sorted(ln['frags'],key=lambda x:x['x0']); kept=[]
        for f in fr:
            if kept and f['x0']<kept[-1]['x1']-25:
                if len(f['text'])>len(kept[-1]['text']): kept[-1]=f
                continue
            kept.append(f)
        out.append(''.join(k['text'] for k in kept))
    name=''; dlg=out
    if out and len(out[0])<=10 and len(out)>1:
        name=out[0]; dlg=out[1:]
    elif out and len(out)==1:
        # only one line: maybe name only (no dialogue yet)
        if len(out[0])<=10: name=out[0]; dlg=[]
        else: dlg=out
    return name, dlg, lines
def process(bv):
    frames_for(bv)
    fs,segs,diffs=segment(bv)
    H=Image.open(f'media/xy_frames/{bv}/{fs[0]}').height
    slides=[]
    for k,(b,e) in enumerate(segs):
        if e-b<1: continue
        cands=sorted(set([e,max(b,e-1),max(b,e-2),max(b,e-3)]))
        trials=[]
        for fi in cands:
            p=f'media/xy_frames/{bv}/{fs[fi]}'
            items=ocr_items(p); name,dlg,lines=parse(items,H)
            trials.append({'fi':fi,'frame':fs[fi],'name':name,'dlg':dlg,'total':sum(len(x) for x in dlg),'lines':[{'yc':round(l['yc']),'text':''.join(f['text'] for f in sorted(l['frags'],key=lambda z:z['x0']))} for l in lines]})
        # choose: prefer with name and dialogue, then max total, then later frame
        scored=sorted(trials,key=lambda t:((1 if t['name'] else 0)+(1 if t['dlg'] else 0), t['total'], t['fi']))
        best=scored[-1]
        if not best['name'] and not best['dlg']: continue
        slides.append({'idx':len(slides)+1,'b':b,'e':e,'frame':best['frame'],'fi':best['fi'],'name':best['name'],'dlg':best['dlg'],
                       'trials':[{'frame':t['frame'],'name':t['name'],'dlg':t['dlg']} for t in trials]})
    # name sheet
    H0=H
    rows=len(slides); RW=560; RH=64
    sheet=Image.new('RGB',(RW+56,rows*RH+8),'white'); dr=ImageDraw.Draw(sheet)
    for i,s in enumerate(slides):
        im=Image.open(f'media/xy_frames/{bv}/{s["frame"]}')
        # find name line y from trials? approximate using OCR lines stored in trial; store name_y
        crop=im.crop((240,590,1180,690)).resize((RW,int(100*RW/940)))
        sheet.paste(crop,(52,i*RH+4))
        dr.text((6,i*RH+24),f"#{s['idx']}",fill='black')
    os.makedirs('data/xy_names',exist_ok=True); sheet.save(f'data/xy_names/{bv}.jpg',quality=90)
    return bv,slides,diffs
if __name__=='__main__':
    bvs=sys.argv[1:]
    t0=time.time()
    with Pool(5) as pool:
        for bv,slides,diffs in pool.imap_unordered(process,bvs):
            json.dump({'slides':slides},open(f'data/xy_slides_{bv}.json','w'),ensure_ascii=False,indent=1)
            print('done',bv,len(slides),'%.0fs'%(time.time()-t0),flush=True)
    print('ALL DONE %.0fs'%(time.time()-t0))
