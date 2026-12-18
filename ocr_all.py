import json, os, sys, time
from multiprocessing import Pool
def build_tasks():
    meta=json.load(open('data/videos_meta.json'))
    tasks=[]
    for m in meta:
        bv=m['bvid']
        if os.path.exists(f'data/ocr/{bv}.json'): continue
        d=f'media/frames/{bv}'
        for i,f in enumerate(sorted(os.listdir(d)),1):
            tasks.append((bv,i,f'{d}/{f}'))
    return tasks
_ocr=None
def work(t):
    global _ocr
    bv,i,p=t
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
    return (bv,i,items)
if __name__=='__main__':
    tasks=build_tasks()
    print('tasks',len(tasks),flush=True)
    results={}; t0=time.time()
    with Pool(7) as pool:
        for k,(bv,i,items) in enumerate(pool.imap_unordered(work,tasks,chunksize=4)):
            results.setdefault(bv,{})[i]=items
            if k%200==0:
                print('done',k,'/',len(tasks),'%.0fs'%(time.time()-t0),flush=True)
    meta=json.load(open('data/videos_meta.json'))
    for m in meta:
        bv=m['bvid']
        if bv in results:
            arr=[{'idx':i,'items':results[bv].get(i,[])} for i in range(1,max(results[bv])+1)]
            json.dump(arr,open(f'data/ocr/{bv}.json','w'),ensure_ascii=False)
            print('saved',bv,len(arr),flush=True)
    print('ALL DONE %.0fs'%(time.time()-t0),flush=True)
