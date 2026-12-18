import json, subprocess, urllib.parse, re, time, sys
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
def search(kw,page=1,order='pubdate'):
    url="https://api.bilibili.com/x/web-interface/search/type?search_type=video&keyword="+urllib.parse.quote(kw)+f"&page={page}&order={order}"
    r=subprocess.run(["curl","-sS","-m","25","-A",UA,"-b","data/cookies.txt","-H","Referer: https://search.bilibili.com/",url],capture_output=True,text=True)
    try: return json.loads(r.stdout)
    except: return {"_raw":r.stdout[:200]}
found={}
kws=["Bang Dream 国服2026 生日全员祝福语音","Bang Dream 2026 生日全员祝福语音","青青叶摩卡","Bang Dream 生日全员祝福语音"]
for kw in kws:
    for page in range(1,11):
        d=search(kw,page)
        if d.get('code')!=0:
            print('ERR',kw,page,d.get('code'),d.get('message'),flush=True); time.sleep(5); continue
        res=(d.get('data') or {}).get('result') or []
        for it in res:
            if it.get('author')=='青青叶摩卡':
                title=re.sub('<.*?>','',it.get('title',''))
                if title not in found: found[title]={"bvid":it['bvid'],"pubdate":it.get('pubdate'),"play":it.get('play')}
        if page%3==0: print(kw,page,'found',len(found),flush=True)
        time.sleep(1.2)
print('TOTAL',len(found))
for t,v in sorted(found.items(),key=lambda x:x[1]['pubdate']): print(v['bvid'],v['pubdate'],v['play'],t)
json.dump(found,open('data/up_found.json','w'),ensure_ascii=False,indent=1)
