import time
from rapidocr_onnxruntime import RapidOCR
ocr=RapidOCR()
for n in [3, 10, 20]:
    p=f"media/frames/BV1wp776AEoD/f_{n:03d}.jpg"
    t=time.time(); res,_=ocr(p)
    print('==',p,'t=%.1fs'%(time.time()-t), 'n=', len(res) if res else 0)
    if res:
        for item in res:
            box,text,score=item[0],item[1],item[2]
            ys=[pt[1] for pt in box]; xs=[pt[0] for pt in box]
            print(f"  y={min(ys):.0f}-{max(ys):.0f} x={min(xs):.0f}-{max(xs):.0f} {score} | {text}")
