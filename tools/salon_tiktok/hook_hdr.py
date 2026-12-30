import subprocess
from playwright.sync_api import sync_playwright
CSS="*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;background:transparent;position:relative;font-family:'Noto Serif CJK JP','Noto Sans CJK JP',serif;color:#fff}.shade{position:absolute;left:0;right:0;top:0;height:820px;background:linear-gradient(rgba(0,0,0,.45),rgba(0,0,0,0))}.ttl{position:absolute;left:0;right:0;text-align:center;text-shadow:0 3px 12px rgba(0,0,0,.55)}"
J="font-family:Noto Sans CJK JP;font-weight:900;paint-order:stroke"
def h(top,big,red,bs,ts=72,note=''): return f"<div class=shade></div><div class=ttl style='top:600px'><div style='{J};font-size:{ts}px;color:#fff;-webkit-text-stroke:3px #000'>{top}</div><div style='{J};font-size:{bs}px;line-height:1.15;margin-top:18px;color:#f6d77a;-webkit-text-stroke:6px #1b2e22'>{big}</div><div style='display:inline-block;margin-top:24px;background:#e0412f;color:#fff;{J};font-size:56px;padding:8px 30px;border-radius:14px'>{red}</div>"+(f"<div style='margin-top:18px;{J.replace('900','700')};font-size:36px;color:#fff;-webkit-text-stroke:2px #000'>{note}</div>" if note else '')+"</div>"
R={'1231':(h('予約は埋まっているのに…','1日1頭','で年180万円の差',150,72,'（例）1頭6,000円・月25日'),'IMG_4764.mov',6.0,202),'0101':(h('すぐ辞めてしまうのは…','合う・合わない','がある',120),'IMG_4758.mov',6.0,193),'04':(h('毎回「次はどこ？」…','順番を1つ','に決めて教える',140),'IMG_4846.mov',16.0,161),'08':(h('先輩によって、言うことが違う…','言い方の型','をそろえる',140,62),'IMG_4837.mov',20.0,144)}
import sys;U=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium');g=b.new_page(viewport={'width':1080,'height':1920})
    for k,v in R.items(): g.set_content(f'<style>{CSS}</style>{v[0]}');g.wait_for_timeout(300);g.screenshot(path=f'hk/{k}.png',omit_background=True)
    b.close()
Z="zscale=t=linear:npl=130,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,eq=gamma=1.06:saturation="
for k,(_,f,s,n) in R.items():
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(s),'-t','7','-i',f'{U}/{f}','-loop','1','-t','7','-i',f'hk/{k}.png','-filter_complex',f"[0:v]{Z}{0.82 if k=="04" else 0.95},scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=30,setsar=1[v];[v][1:v]overlay=0:0,trim=end_frame={n},format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv[o]",'-map','[o]','-c:v','libx264','-qp','0','-preset','ultrafast',f'hk/{k}.mkv'],check=True)
