import json, re, time
from bsearch import search
found={}
kws=["Bang Dream 2026 生日全员祝福语音","Bang Dream 生日全员祝福语音","青青叶摩卡 生日","青青叶摩卡 BangDream","bangdream 国服 2026 生日 语音","Bang Dream 2026 生日 全员祝福"]
for kw in kws:
    for order in ["totalrank","pubdate"]:
        for page in range(1,9):
            d=search(kw+f"&order={order}",page)
            res=(d.get('data') or {}).get('result') or []
            if not res: break
            for it in res:
                if it.get('author')=='青青叶摩卡':
                    title=re.sub('<.*?>','',it.get('title',''))
                    found[it['bvid']]={"title":title,"pubdate":it.get('pubdate'),"play":it.get('play'),"dur":it.get('duration')}
            time.sleep(0.5)
print(len(found))
for bv,v in sorted(found.items(),key=lambda x:x[1]['pubdate']):
    print(bv,v['pubdate'],v['play'],v['title'])
json.dump(found,open('data/up_videos.json','w'),ensure_ascii=False,indent=1)
