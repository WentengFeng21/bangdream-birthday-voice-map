import json, subprocess, sys, time, urllib.parse
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
def search(kw, page=1):
    url="https://api.bilibili.com/x/web-interface/wbi/search/type?search_type=video&keyword="+urllib.parse.quote(kw)+f"&page={page}"
    r=subprocess.run(["curl","-sS","-m","25","-A",UA,"-H","Referer: https://search.bilibili.com/",url],capture_output=True,text=True)
    try: return json.loads(r.stdout)
    except: return {"_raw":r.stdout[:200]}
if __name__=='__main__':
    for kw in sys.argv[1:]:
        d=search(kw)
        print('###',kw,'code',d.get('code'),d.get('message'))
        for it in (d.get('data') or {}).get('result') or []:
            import re
            title=re.sub('<.*?>','',it.get('title',''))
            print(f"  {it.get('bvid')} | {it.get('author')} | {it.get('pubdate')} | play={it.get('play')} | {title}")
        time.sleep(1)
