import json, subprocess, os, time
meta=json.load(open('data/videos_meta.json'))
os.makedirs('media/raw',exist_ok=True)
for m in meta:
    bv=m['bvid']; out=f'media/raw/{bv}.mp4'
    if os.path.exists(out) and os.path.getsize(out)>100000:
        print('skip',bv); continue
    cmd=['.venv/bin/yt-dlp','-q','--no-warnings','--no-playlist','-f','30080/30064/30032','-o',out,f'https://www.bilibili.com/video/{bv}']
    t=time.time()
    r=subprocess.run(cmd,capture_output=True,text=True)
    ok=os.path.exists(out)
    print(bv, 'ok' if ok else 'FAIL', '%.1fs'%(time.time()-t), r.stderr.strip()[-200:] if not ok else '', flush=True)
    time.sleep(1.5)
