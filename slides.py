import json, os, sys, time
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageOps, ImageDraw

def segment(bv):
    d=f'media/frames/{bv}'; fs=sorted(os.listdir(d))
    small=[np.asarray(Image.open(f'{d}/{f}').convert('L').resize((48,56)),dtype=np.float32) for f in fs]
    diffs=[0.0]+[float(np.abs(small[i]-small[i-1]).mean()) for i in range(1,len(fs))]
    bounds=[0]
    for i in range(len(fs)):
        lo=max(0,i-2); hi=min(len(fs),i+3)
        if diffs[i]>=15 and diffs[i]==max(diffs[lo:hi]) and i-bounds[-1]>=3:
            bounds.append(i)
    segs=[]
    for k,b in enumerate(bounds):
        e=(bounds[k+1]-1) if k+1<len(bounds) else len(fs)-1
        segs.append((b,e))
    return fs,segs,diffs

_ocr=None
def ocr_full(p):
    global _ocr
    if _ocr is None:
        from rapidocr_onnxruntime import RapidOCR
        _ocr=RapidOCR()
    res,_=_ocr(p)
    items=[]
    for it in (res or []):
        box,text,score=it[0],it[1],float(it[2])
        xs=[pt[0] for pt in box]; ys=[pt[1] for pt in box]
        items.append({'text':text,'score':round(score,3),'x0':round(min(xs)),'x1':round(max(xs)),'y0':round(min(ys)),'y1':round(max(ys))})
    return items
def rec_crop(p):
    global _ocr
    if _ocr is None:
        from rapidocr_onnxruntime import RapidOCR
        _ocr=RapidOCR()
    im=Image.open(p).crop((45,900,420,1012))
    g=ImageOps.autocontrast(ImageOps.grayscale(im))
    arr=np.array(g.convert('RGB'))[:,:,::-1].copy()
    res,_=_ocr(arr, use_det=False, use_cls=False, use_rec=True)
    if not res: return None,0
    return res[0][1], round(float(res[0][2]),2)

def parse_frame(items):
    name_cands=[]; lines=[]
    for it in items:
        if 890<=it['y0']<1015 and it['y1']<=1025 and it['x0']<420 and len(it['text'])<=8:
            name_cands.append(it)
        elif 1015<=it['y0']<1210 and it['x0']<230:
            lines.append(it)
    lines.sort(key=lambda x:(x['y0'],x['x0']))
    # merge same line fragments
    merged=[]
    for l in lines:
        if merged and abs(l['y0']-merged[-1]['y0'])<40:
            merged[-1]={'text':merged[-1]['text']+l['text'],'y0':min(l['y0'],merged[-1]['y0']),'score':min(l['score'],merged[-1]['score'])}
        else:
            merged.append({'text':l['text'],'y0':l['y0'],'score':l['score']})
    return name_cands, merged

def process(bv):
    fs,segs,diffs=segment(bv)
    slides=[]
    for k,(b,e) in enumerate(segs):
        if e-b<2: continue
        main=e; alt=max(b,e-2)
        p=f'media/frames/{bv}/{fs[main]}'; pa=f'media/frames/{bv}/{fs[alt]}'
        items=ocr_full(p); nc,lines=parse_frame(items)
        nan,ns=rec_crop(p)
        items2=ocr_full(pa); nc2,lines2=parse_frame(items2)
        slide={'idx':len(slides)+1,'b':b,'e':e,'frame':fs[main],'frame_alt':fs[alt],
               'name_det':[c['text'] for c in nc],'name_rec':[nan,ns],
               'lines':[l['text'] for l in lines],'lines_alt':[l['text'] for l in lines2],
               'score':min([l['score'] for l in lines]) if lines else 0,
               'name_det_alt':[c['text'] for c in nc2]}
        slides.append(slide)
    # contact sheet of name plates (one strip)
    W=520; H=110
    sheet=Image.new('RGB',(760,len(slides)*H+10),'white')
    dr=ImageDraw.Draw(sheet)
    for i,s in enumerate(slides):
        im=Image.open(f'media/frames/{bv}/{s["frame"]}').crop((30,890,560,1020)).resize((530,130))
        im=im.resize((int(530*0.82),int(130*0.82)))
        sheet.paste(im,(110,i*H+2))
        dr.text((10,i*H+45),f"#{s['idx']}",fill='black')
    os.makedirs('data/name_sheets',exist_ok=True)
    sheet.save(f'data/name_sheets/{bv}.jpg',quality=88)
    return bv,slides

if __name__=='__main__':
    bvs=sys.argv[1:]
    if not bvs:
        meta=json.load(open('data/videos_meta.json')); bvs=[m['bvid'] for m in meta]
    t0=time.time()
    out={}
    with Pool(5) as pool:
        for bv,slides in pool.imap_unordered(process,bvs):
            json.dump(slides,open(f'data/slides_{bv}.json','w'),ensure_ascii=False,indent=1)
            print('done',bv,len(slides),'%.0fs'%(time.time()-t0),flush=True)
            out[bv]=slides
    print('ALL',len(out),'%.0fs'%(time.time()-t0))
