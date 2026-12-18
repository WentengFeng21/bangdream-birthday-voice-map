import json, subprocess, time, os
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
def get(url):
    r=subprocess.run(["curl","-sS","-m","25","-A",UA,"-H","Referer: https://www.bilibili.com/",url],capture_output=True,text=True)
    try: return json.loads(r.stdout)
    except Exception as e: return {"_raw":r.stdout[:500],"_err":str(e)}
d=json.load(open('data/season_1.json'))
archives=d['data']['archives']
out=[]
for a in archives:
    bv=a['bvid']
    v=get(f"https://api.bilibili.com/x/web-interface/view?bvid={bv}")
    dd=v.get('data',{})
    cid=dd.get('cid'); aid=dd.get('aid')
    rep=get(f"https://api.bilibili.com/x/v2/reply?type=1&oid={aid}&sort=2&ps=49&pn=1")
    replies=(rep.get('data') or {}).get('replies') or []
    rc=[]
    for r in replies:
        rc.append({"user":r['member']['uname'],"mid":r['member']['mid'],"like":r['like'],"msg":r['content']['message'],"ctime":r['ctime']})
        for sub in (r.get('replies') or []):
            rc.append({"user":sub['member']['uname'],"mid":sub['member']['mid'],"like":sub['like'],"msg":sub['content']['message'],"ctime":sub['ctime'],"sub":True})
    out.append({"bvid":bv,"aid":aid,"cid":cid,"title":dd.get('title'),"desc":dd.get('desc'),"duration":dd.get('duration'),"pubdate":dd.get('pubdate'),"stat":dd.get('stat'),"replies":rc,"reply_count":(rep.get('data') or {}).get('page',{}).get('count')})
    print(bv, dd.get('title'), '| desc:',repr(dd.get('desc')), '| replies:',len(rc))
    time.sleep(0.6)
json.dump(out,open('data/videos_meta.json','w'),ensure_ascii=False,indent=1)
