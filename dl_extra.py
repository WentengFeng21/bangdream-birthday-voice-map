import json, subprocess, os, sys, time
bvs=sys.argv[1:]
os.makedirs('media/raw_extra',exist_ok=True)
for bv in bvs:
    out=f'media/raw_extra/{bv}.mp4'
    if os.path.exists(out) and os.path.getsize(out)>50000:
        print('skip',bv,flush=True); continue
    cmd=['.venv/bin/yt-dlp','--no-warnings','--no-playlist','-f','30080/30064/30032/30016','-o',out,f'https://www.bilibili.com/video/{bv}']
    t=time.time(); r=subprocess.run(cmd,capture_output=True,text=True)
    ok=os.path.exists(out) and os.path.getsize(out)>50000
    print(bv,'ok' if ok else 'FAIL','%.1fs'%(time.time()-t),(r.stderr.strip()[-160:] if not ok else ''),flush=True)
    time.sleep(1.2)
