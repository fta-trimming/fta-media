#!/usr/bin/env python3
# 「使い方動画は、LINEで受け取れます」のストーリーズ（12秒・音なし・1080x1920）
# 使い方: python3 mk.py <fta|cut> <合言葉> <シート名> <使い方動画のmp4> <出力.mp4> [始まりの秒=8]
import sys,subprocess,html,os
from playwright.sync_api import sync_playwright
acc,kw,name,src,out=sys.argv[1:6]; ss=sys.argv[6] if len(sys.argv)>6 else '8'
C={'fta':('#24402f','#f6d77a','#3d6b4f'),'cut':('#2a1b14','#f2d06b','#4a3428')}[acc]
X,Y,W,H=322,470,436,775
e=html.escape
H_=f'''<meta charset=utf-8><style>*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1920px;font-family:'Noto Sans CJK JP';color:#fff;position:relative;text-align:center}}
.a{{position:absolute;left:80px;right:80px}}b{{color:{C[1]}}}
.f{{position:absolute;left:{X-14}px;top:{Y-14}px;width:{W+28}px;height:{H+28}px;border:14px solid #fff;border-radius:44px}}
.s{{background:{C[2]};border-radius:28px;padding:22px 36px;font-size:38px;font-weight:700;line-height:1.45;text-align:left;display:flex;align-items:center;gap:26px}}
.n{{background:{C[1]};color:{C[0]};min-width:60px;height:60px;border-radius:50%;font-weight:900;font-size:36px;line-height:60px;text-align:center}}</style>
<div class=a style="top:206px;font-size:36px;font-weight:700;opacity:.92">「{e(name)}」の</div>
<div class=a style="top:262px;font-size:68px;font-weight:900;line-height:1.2">使い方動画は<br><b>LINEで受け取れます</b></div>
<div class=f></div>
<div class=a style="top:1290px"><div class=s><span class=n>1</span><span>公式LINE「<b>藤原とりみんぐ堂</b>」を追加<br><span style="font-size:32px;font-weight:500">LINEのID検索：@fujiwaratrim</span></span></div>
<div class=s style="margin-top:16px"><span class=n>2</span><span>トークで「<b style="font-size:50px">{e(kw)}</b>」と送る</span></div></div>
<div class=a style="top:1640px;font-size:32px;font-weight:500;line-height:1.5">シートは、今日のリールのコメント欄に<br>「{e(kw)}」と書くと、DMで届きます</div>'''
with sync_playwright() as p:
    kwb={'executable_path':'/opt/pw-browsers/chromium'} if os.path.exists('/opt/pw-browsers/chromium') and os.path.isfile('/opt/pw-browsers/chromium') else {}
    b=p.chromium.launch(**kwb); g=b.new_page(viewport={'width':1080,'height':1920}); g.set_content(H_); g.evaluate('document.fonts.ready'); g.screenshot(path=out+'.png',omit_background=True); b.close()
subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'color=c={C[0]}:s=1080x1920:r=30:d=12','-ss',ss,'-t','12','-i',src,'-i',out+'.png','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-filter_complex',f'[1:v]scale={W}:{H}:flags=lanczos,setsar=1[v];[0:v][v]overlay={X}:{Y}[a];[a][2:v]overlay=0:0,format=yuv420p[o]','-map','[o]','-map','3:a','-t','12','-c:v','libx264','-preset','slow','-crf','16','-c:a','aac','-movflags','+faststart',out],check=True); os.remove(out+'.png')
