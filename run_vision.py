import json, subprocess, glob, os
files=sorted(glob.glob('data/xy_slides_BV*.json'))
paths=set(); meta={}
for f in files:
    bv=os.path.basename(f)[10:-5]; d=json.load(open(f))['slides']; meta[bv]=d
    for s in d:
        b,e=s['b'],s['e']
        for fi in sorted(set([e,max(b,e-1),max(b,e-2),max(b,e-3)])):
            paths.add(f'media/xy_frames/{bv}/f_{fi+1:03d}.jpg')
paths=sorted(paths); print('frames',len(paths),flush=True)
out={}
CH=70
for i in range(0,len(paths),CH):
    chunk=paths[i:i+CH]
    r=subprocess.run(['./vision_ocr']+chunk,capture_output=True,text=True)
    try: out.update(json.loads(r.stdout))
    except Exception as e: print('ERR chunk',i,e,r.stderr[:200])
    print('done',min(i+CH,len(paths)),flush=True)
json.dump(out,open('data/xy_vision.json','w'),ensure_ascii=False)
print('items frames',len(out))
