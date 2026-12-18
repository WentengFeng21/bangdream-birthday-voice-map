import json, sys
import slides_final as sf
bv,by0,by1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
sf.detect_band=lambda bv:(by0,by1)
bv,sl=sf.process(bv)
json.dump(sl,open(f'data/slides3_{bv}.json','w'),ensure_ascii=False,indent=1)
for s in sl:
    if s['lines'] or s['name_det']:
        print(f"#{s['idx']:2d} det[{','.join(s['name_det'])}] | {' / '.join(s['lines'])}")
