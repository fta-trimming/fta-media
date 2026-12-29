#!/usr/bin/env python3
# 「使い方動画は、LINEで受け取れます」のストーリーズ（12秒・音なし・1080x1920）
# 使い方: python3 mk.py <fta|cut> <合言葉> <シート名> <使い方動画のmp4> <出力.mp4> [始まりの秒=8]
import sys,subprocess,html,os
from playwright.sync_api import sync_playwright
acc,kw,name,src,out=sys.argv[1:6]; ss=sys.argv[6] if len(sys.argv)>6 else '8'
C={'fta':('#24402f','#f6d77a','#3d6b4f'),'cut':('#2a1b14','#f2d06b','#4a3428')}[acc]
X,Y,W,H=332,684,416,680
e=html.escape
H_=f'''<meta charset=utf-8><style>*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1920px;font-family:'Noto Sans CJK JP';color:#fff;position:relative;text-align:center}}
.a{{position:absolute;left:70px;right:70px}}
.f{{position:absolute;left:{X-14}px;top:{Y-14}px;width:{W+28}px;height:{H+28}px;border:14px solid #fff;border-radius:44px}}
.p{{position:absolute;left:{X+W//2-62}px;top:{Y+H//2-62}px;width:124px;height:124px;border-radius:50%;background:rgba(255,255,255,.94)}}
.p:after{{content:'';position:absolute;left:46px;top:32px;border-left:48px solid {C[0]};border-top:30px solid transparent;border-bottom:30px solid transparent}}</style>
<div class=a style="top:222px;font-size:46px;font-weight:700;line-height:1.35">コメントで受け取った<br>プレゼントシートの</div>
<div class=a style="top:366px"><span style="display:inline-block;background:{C[1]};color:{C[0]};border-radius:26px;padding:18px 36px 26px;white-space:nowrap;font-size:82px;font-weight:900;line-height:1.22">使い方動画は<br>LINE登録で見られます</span></div>
<div class=f></div>
<div class=a style="top:1420px;background:#fff;color:{C[0]};border-radius:34px;padding:30px 20px 34px">
<div style="font-size:40px;font-weight:700">公式LINE「藤原とりみんぐ堂」を登録して</div>
<div style="font-size:64px;font-weight:900;line-height:1.35;margin-top:6px">「<span style="background:linear-gradient(transparent 62%,{C[1]} 62%)">{e(kw)}</span>」と送る</div>
<div style="font-size:34px;font-weight:500;margin-top:10px">LINEのID検索：@fujiwaratrim</div></div>'''
with sync_playwright() as p:
    kwb={'executable_path':'/opt/pw-browsers/chromium'} if os.path.exists('/opt/pw-browsers/chromium') and os.path.isfile('/opt/pw-browsers/chromium') else {}
    b=p.chromium.launch(**kwb); g=b.new_page(viewport={'width':1080,'height':1920}); g.set_content(H_); g.evaluate('document.fonts.ready'); g.screenshot(path=out+'.png',omit_background=True); b.close()
subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i',f'color=c={C[0]}:s=1080x1920:r=30:d=12','-ss',ss,'-t','12','-i',src,'-i',out+'.png','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-filter_complex',f'[1:v]scale={W}:-2:flags=lanczos,crop={W}:{H}:0:20,setsar=1[v];[0:v][v]overlay={X}:{Y}[a];[a][2:v]overlay=0:0,format=yuv420p[o]','-map','[o]','-map','3:a','-t','12','-c:v','libx264','-preset','slow','-crf','16','-c:a','aac','-movflags','+faststart',out],check=True); os.remove(out+'.png')
