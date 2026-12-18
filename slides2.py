import json, os, sys, time, glob
from multiprocessing import Pool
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
def parse(items):
    names=[]; frags=[]
    for it in items:
        if 885<=it['y0']<1020 and it['y1']<=1030 and it['x0']<430 and len(it['text'])<=10 and it['y1']-it['y0']>=30:
            names.append(it)
        elif 1025<=it['y0']<1215 and it['y1']<=1225:
            frags.append(it)
    # group frags into lines by y center
    frags.sort(key=lambda x:(x['y0'],x['x0']))
    lines=[]
    for f in frags:
        yc=(f['y0']+f['y1'])/2
        if lines and abs(yc-lines[-1]['yc'])<30:
            lines[-1]['frags'].append(f); lines[-1]['yc']=(lines[-1]['yc']*0.5+yc*0.5)
        else:
            lines.append({'yc':yc,'frags':[f]})
    out=[]
    for ln in lines:
        # drop fragmented duplicates overlapping another fragment: keep all sorted by x0, but if next.x0 < prev.x0+... overlap heavily and text is substring, skip
        fr=sorted(ln['frags'],key=lambda x:x['x0'])
        kept=[]
        for f in fr:
            if kept and f['x0']<kept[-1]['x1']-20:
                # overlapping: choose longer text
                if len(f['text'])>len(kept[-1]['text']): kept[-1]=f
                continue
            kept.append(f)
        out.append(''.join(k['text'] for k in kept))
    names.sort(key=lambda x:x['x0'])
    return [n['text'] for n in names], out
def process(bv):
    sl=json.load(open(f'data/slides_{bv}.json'))
    for s in sl:
        e=s['e']; b=s['b']
        cand_frames=sorted(set([e, max(b,e-1), max(b,e-3), max(b,e-5)]))
        best=None
        trials=[]
        for fi in cand_frames:
            p=f'media/frames/{bv}/f_{fi+1:03d}.jpg'
            if not os.path.exists(p): continue
            items=ocr_items(p)
            nm,lines=parse(items)
            tot=sum(len(x) for x in lines)
            trials.append({'frame':fi+1,'names':nm,'lines':lines,'total':tot})
        # choose trial with max total that still has same dominant lines; prefer later frame on tie
        trials_sorted=sorted(trials,key=lambda t:(t['total'],t['frame']))
        best=trials_sorted[-1]
        s['name_det']=best['names']; s['lines']=best['lines']; s['best_frame']=best['frame']
        s['trials']=[{'frame':t['frame'],'names':t['names'],'total':t['total']} for t in trials]
        s['lines_by_frame']={str(t['frame']):t['lines'] for t in trials}
    return bv,sl
if __name__=='__main__':
    bvs=sys.argv[1:] or [os.path.basename(p)[7:-5] for p in glob.glob('data/slides_BV*.json')]
    t0=time.time()
    with Pool(5) as pool:
        for bv,sl in pool.imap_unordered(process,bvs):
            json.dump(sl,open(f'data/slides2_{bv}.json','w'),ensure_ascii=False,indent=1)
            print('done',bv,len(sl),'%.0fs'%(time.time()-t0),flush=True)
    print('ALL DONE %.0fs'%(time.time()-t0))
