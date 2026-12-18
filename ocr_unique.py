import json, os, time
from multiprocessing import Pool
_ocr=None
def work(t):
    global _ocr
    bv,f,p=t
    if _ocr is None:
        from rapidocr_onnxruntime import RapidOCR
        _ocr=RapidOCR()
    res,_=_ocr(p)
    items=[]
    if res:
        for it in res:
            box,text,score=it[0],it[1],float(it[2])
            xs=[pt[0] for pt in box]; ys=[pt[1] for pt in box]
            items.append({'text':text,'score':round(score,3),'x0':round(min(xs)),'x1':round(max(xs)),'y0':round(min(ys)),'y1':round(max(ys))})
    return (bv,f,items)
if __name__=='__main__':
    uniq=json.load(open('data/unique_frames.json'))
    tasks=[(bv,f,f'media/frames/{bv}/{f}') for bv,fs in uniq.items() for f in fs]
    print('tasks',len(tasks),flush=True)
    results={}; t0=time.time()
    with Pool(5) as pool:
        for k,(bv,f,items) in enumerate(pool.imap_unordered(work,tasks,chunksize=2)):
            results.setdefault(bv,{})[f]=items
            if k%50==0: print('done',k,'/',len(tasks),'%.0fs'%(time.time()-t0),flush=True)
    for bv in uniq:
        arr=[{'frame':f,'items':results[bv].get(f,[])} for f in uniq[bv]]
        json.dump(arr,open(f'data/ocr/{bv}.json','w'),ensure_ascii=False)
    print('ALL DONE %.0fs'%(time.time()-t0),flush=True)
