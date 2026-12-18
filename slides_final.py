import json, os, sys, time, glob
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw
_ocr=None
def get_ocr():
    global _ocr
    if _ocr is None:
        from rapidocr_onnxruntime import RapidOCR
        _ocr=RapidOCR()
    return _ocr
def ocr_items(p):
    ocr=get_ocr()
    res,_=ocr(p)
    items=[]
    for it in (res or []):
        box,text,score=it[0],it[1],float(it[2])
        xs=[pt[0] for pt in box]; ys=[pt[1] for pt in box]
        items.append({'text':text,'score':round(score,3),'x0':round(min(xs)),'x1':round(max(xs)),'y0':round(min(ys)),'y1':round(max(ys))})
    return items
def detect_band(bv):
    d=f'media/frames/{bv}'; fs=sorted(os.listdir(d))
    best=None
    for fi in [len(fs)//5, len(fs)//3, len(fs)//2, 2*len(fs)//3, 4*len(fs)//5, len(fs)-20]:
        if fi<0 or fi>=len(fs): continue
        im=np.asarray(Image.open(f'{d}/{fs[fi]}').convert('RGB')).astype(np.int16)
        R,G,B=im[:,:,0],im[:,:,1],im[:,:,2]
        pink=(R>190)&(G<110)&(B>60)&(B<190)&((R-G)>90)
        rows=pink.mean(axis=1)
        idx=np.where(rows>0.08)[0]
        runs=[]; st=None; prev=None
        for i in idx:
            if st is None: st=prev=i
            elif i-prev<=3: prev=i
            else: runs.append((st,prev)); st=prev=i
        if st is not None: runs.append((st,prev))
        runs=[r for r in runs if r[1]-r[0]>=25]
        for r in runs:
            area=float(pink[r[0]:r[1]+1].mean())*(r[1]-r[0])
            if best is None or area>best[0]: best=(area,r[0],r[1],fs[fi])
    return int(best[1]),int(best[2])
def parse(items, band):
    by0,by1=band
    names=[]; frags=[]
    for it in items:
        yc=(it['y0']+it['y1'])/2
        if by0-14<=yc<=by1+14 and it['x0']<600 and len(it['text'])<=10 and (it['y1']-it['y0'])>=25:
            names.append(it)
        elif it['y0']>=by1+8 and it['y0']<=by1+300:
            frags.append(it)
    frags.sort(key=lambda x:(x['y0'],x['x0']))
    lines=[]
    for f in frags:
        yc=(f['y0']+f['y1'])/2
        placed=False
        for ln in lines:
            if abs(yc-ln['yc'])<24:
                ln['frags'].append(f); placed=True; break
        if not placed: lines.append({'yc':yc,'frags':[f]})
    lines.sort(key=lambda l:l['yc'])
    out=[]
    for ln in lines:
        fr=sorted(ln['frags'],key=lambda x:x['x0'])
        kept=[]
        for f in fr:
            if kept and f['x0']<kept[-1]['x1']-15:
                if len(f['text'])>len(kept[-1]['text']): kept[-1]=f
                continue
            kept.append(f)
        out.append(''.join(k['text'] for k in kept))
    names.sort(key=lambda x:x['x0'])
    return [n['text'] for n in names], out
def process(bv):
    band=detect_band(bv)
    sl=json.load(open(f'data/slides_{bv}.json'))
    for s in sl:
        e=s['e']; b=s['b']
        cands=sorted(set([e,max(b,e-1),max(b,e-2),max(b,e-3),max(b,e-4),max(b,e-5)]))
        trials=[]
        for fi in cands:
            p=f'media/frames/{bv}/f_{fi+1:03d}.jpg'
            if not os.path.exists(p): continue
            nm,lines=parse(ocr_items(p),band)
            trials.append({'frame':fi+1,'names':nm,'lines':lines,'total':sum(len(x) for x in lines)})
        best=sorted(trials,key=lambda t:(t['total'],t['frame']))[-1]
        s['band']=band; s['name_det']=best['names']; s['lines']=best['lines']; s['best_frame']=best['frame']
        s['trials']=[{'frame':t['frame'],'names':t['names'],'total':t['total']} for t in trials]
        s['lines_by_frame']={str(t['frame']):t['lines'] for t in trials}
    # name sheet
    W=420; H=110
    rows=len(sl)
    sheet=Image.new('RGB',(W+70,rows*H+10),'white'); dr=ImageDraw.Draw(sheet)
    for i,s in enumerate(sl):
        im=Image.open(f'media/frames/{bv}/{s["frame"]}').crop((20,max(0,band[0]-28),640,band[1]+18))
        im=im.resize((W,int(im.height*W/im.width)))
        sheet.paste(im,(58,i*H+4))
        dr.text((10,i*H+45),f"#{s['idx']}",fill='black')
    os.makedirs('data/name_sheets2',exist_ok=True)
    sheet.save(f'data/name_sheets2/{bv}.jpg',quality=90)
    return bv,sl
if __name__=='__main__':
    bvs=sys.argv[1:] or [os.path.basename(p)[7:-5] for p in glob.glob('data/slides_BV*.json')]
    t0=time.time()
    with Pool(5) as pool:
        for bv,sl in pool.imap_unordered(process,bvs):
            json.dump(sl,open(f'data/slides3_{bv}.json','w'),ensure_ascii=False,indent=1)
            print('done',bv,len(sl),'%.0fs'%(time.time()-t0),flush=True)
    print('ALL DONE %.0fs'%(time.time()-t0))
