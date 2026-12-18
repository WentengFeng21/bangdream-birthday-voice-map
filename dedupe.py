import json, os, hashlib
from PIL import Image
meta=json.load(open('data/videos_meta.json'))
out={}
def ahash(path,size=16):
    im=Image.open(path).convert('L').resize((size,size))
    px=list(im.getdata()); avg=sum(px)/len(px)
    return sum(1<<i for i,v in enumerate(px) if v>avg)
def ham(a,b): return (a^b).bit_count()
for m in meta:
    bv=m['bvid']; d=f'media/frames/{bv}'
    fs=sorted(os.listdir(d))
    hashes=[ahash(f'{d}/{f}') for f in fs]
    keep=[]
    for idx,h in enumerate(hashes):
        # keep frame if far enough from all frames kept in last 12 frames (covers transitions in/out)
        if all(ham(h,hashes[j])>22 for j in keep[-6:]):
            keep.append(idx)
    out[bv]=[fs[i] for i in keep]
    print(bv,len(fs),'->',len(keep))
json.dump(out,open('data/unique_frames.json','w'))
print('total',sum(len(v) for v in out.values()))
