#!/usr/bin/env python3
# 【12/31 藤原さんの決定】リールの最後は「コメントに「合言葉」」を大きく出して終わる。
# LINEの終わりの画面（使い方動画はLINE登録で…）は足さない（古い形は reel_end_line_old.py）。
# 使い方（前と同じ引数）: python3 reel_end.py <fta|cut> <合言葉> <使わない> <リール.mp4> <出力.mp4>
# ・最後の場面（プレゼントの場面）に、黄色の大きな札「コメントに「合言葉」と書くと、シートがDMで届きます」を重ねる
# ・最後に1.2秒止める（合言葉を読む時間）。すでにLINEの暗い画面が付いている動画は、その画面を切り落とす
import sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
acc,kw,_,src,out=sys.argv[1:6]
G={'fta':(36,64,47,255),'cut':(35,26,23,255)}[acc]; Y=(246,215,122,255)
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
d=dur(src); st=max(0,d-20)
raw=subprocess.check_output(['ffmpeg','-nostdin','-v','error','-ss',str(st),'-i',src,'-vf','fps=10,scale=54:96','-f','rawvideo','-pix_fmt','rgb24','-'])
a=np.frombuffer(raw,np.uint8).reshape(-1,96,54,3).astype(float); m=a.mean(axis=(1,2,3)); n=len(m)
i=n
if acc=='fta':
    while i>0 and m[i-1]<90: i-=1
if i<n:
    ref=np.median(m[max(0,i-30):i-10]); k=i
    while k>1 and m[k-1]<ref-6: k-=1
    k=max(1,k-2); lt=st+k/10
else: lt=d; k=n
diff=np.abs(a[1:]-a[:-1]).mean(axis=(1,2,3)); cut=None
for j in range(k-2,0,-1):
    if diff[j]>12: cut=j+1; break
gs=round((st+cut/10 if cut else lt-6)+0.3,2)
S=2;W,H=1080*S,1920*S; im=Image.new('RGBA',(W,H),(0,0,0,0)); dr=ImageDraw.Draw(im)
B='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'; Bd='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
F=lambda p,s:ImageFont.truetype(p,s*S,index=3)
x0,y0,x1,y1=60*S,1335*S,1020*S,1745*S
dr.rounded_rectangle((x0+8*S,y0+10*S,x1+8*S,y1+10*S),40*S,fill=(0,0,0,70))
dr.rounded_rectangle((x0,y0,x1,y1),40*S,fill=Y,outline=G,width=6*S)
def ct(y,t,f):
    w=dr.textlength(t,font=f); dr.text(((W-w)/2,y),t,font=f,fill=G)
ct(y0+30*S,'コメントに',F(Bd,62))
size=170
while size>90 and dr.textlength('「'+kw+'」',font=F(B,size))>(x1-x0-80*S): size-=10
f=F(B,size); t='「'+kw+'」'; bb=dr.textbbox((0,0),t,font=f)
dr.text(((W-(bb[2]-bb[0]))/2-bb[0],y0+110*S+(200*S-(bb[3]-bb[1]))//2-bb[1]),t,font=f,fill=G)
ct(y1-85*S,'と書くと、シートがDMで届きます',F(Bd,50))
png=out+'.band.png'; im.resize((1080,1920),Image.LANCZOS).save(png)
fc=(f"[0:v]trim=0:{lt},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=1.2[v0];[1:v]format=rgba,fade=t=in:st={gs}:d=0.25:alpha=1[b];"
    f"[v0][b]overlay=0:0:enable='gte(t,{gs})':shortest=1,format=yuv420p[v];[0:a]atrim=0:{lt},asetpts=PTS-STARTPTS,apad=pad_dur=1.2[a]")
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',src,'-loop','1','-i',png,'-filter_complex',fc,'-map','[v]','-map','[a]',
 '-c:v','libx264','-preset','slow','-crf','14','-profile:v','high','-level','4.2','-tune','film','-x264-params','keyint=60:min-keyint=30',
 '-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(lt+1.2),out],check=True)
import os; os.remove(png); print(out,'もと',d,'切った所',lt,'札',gs)
