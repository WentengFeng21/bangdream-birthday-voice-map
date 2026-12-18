import json, subprocess, time, sys
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
bvs=sys.argv[1:]
def get(url):
    r=subprocess.run(["curl","-sS","-m","25","-A",UA,"-b","data/cookies.txt","-H","Referer: https://www.bilibili.com/",url],capture_output=True,text=True)
    try: return json.loads(r.stdout)
    except: return {"_raw":r.stdout[:200]}
out=[]
for bv in bvs:
    d=get(f"https://api.bilibili.com/x/web-interface/view?bvid={bv}")
    dd=d.get('data') or {}
    if not dd: print(bv,'ERR',d.get('code'),d.get('message')); time.sleep(3); continue
    out.append({'bvid':bv,'aid':dd['aid'],'cid':dd['cid'],'title':dd['title'],'author':dd['owner']['name'],'mid':dd['owner']['mid'],'duration':dd['duration'],'desc':dd.get('desc',''),'pubdate':dd['pubdate'],'dim':[dd.get('dimension',{}).get('width'),dd.get('dimension',{}).get('height')]})
    print(bv,'|',dd['owner']['name'],'|',dd['duration'],'s |',dd.get('dimension',{}).get('width'),'x',dd.get('dimension',{}).get('height'),'|',dd['title'],'| desc:',(dd.get('desc') or '')[:80].replace('\n',' '))
    time.sleep(1.0)
json.dump(out,open('data/extra_meta.json','w'),ensure_ascii=False,indent=1)
