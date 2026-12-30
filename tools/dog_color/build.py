from PIL import Image, ImageDraw, ImageFont
import numpy as np, json, wave, subprocess, math
FPS=30; W,H=1080,1920
F="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FC={}
def f(s):
    if s not in FC: FC[s]=ImageFont.truetype(F,s)
    return FC[s]
BG=(35,26,23); Y=(246,215,122); CR=(243,237,227)
M=np.array([[0.367322,0.860646,-0.227968],[0.280085,0.672501,0.047413],[-0.011820,0.042940,0.968881]])
LUT_in=np.where(np.arange(256)/255<=0.04045,(np.arange(256)/255)/12.92,(((np.arange(256)/255)+0.055)/1.055)**2.4)
def dog(im):
    a=LUT_in[np.asarray(im.convert("RGB"))]
    o=np.clip(a@M.T,0,1)
    s=np.where(o<=0.0031308,o*12.92,1.055*o**(1/2.4)-0.055)
    return Image.fromarray((s*255).round().astype("uint8"))
dur=json.load(open('dur.json'))
S=1000
# grass base
g=Image.new("RGB",(S,S),(92,160,70)); d=ImageDraw.Draw(g); rng=np.random.default_rng(3)
for _ in range(3000):
    x,y=rng.integers(0,S),rng.integers(0,S); c=int(rng.integers(120,185))
    d.line([(x,y),(x+int(rng.integers(-8,8)),y-int(rng.integers(14,34)))],fill=(70,c,55),width=4)
BALLS=[((235,40,40),(260,300)),((40,90,230),(730,260)),((250,210,30),(300,720)),((255,140,20),(730,730))]
def toys(t):
    im=g.copy(); d=ImageDraw.Draw(im)
    for i,(c,(x,y)) in enumerate(BALLS):
        tt=t-i*0.12
        if tt<0: continue
        off=0 if tt>1.0 else -abs(math.cos(tt*math.pi*2.2))*380*(1-tt)
        y2=y+off; r=110
        d.ellipse([x-r+10,y+r-20,x+r-10,y+r+10],fill=(60,110,50))
        d.ellipse([x-r,y2-r,x+r,y2+r],fill=c,outline=(30,30,30),width=4)
        d.ellipse([x-62,y2-70,x-18,y2-30],fill=tuple(min(255,v+70) for v in c))
    return im
def ribbons():
    im=Image.new("RGB",(S,S),CR); d=ImageDraw.Draw(im)
    cols=[(220,40,50),(240,120,170),(40,150,70),(250,205,40),(40,95,220),(255,140,20)]
    for i,c in enumerate(cols):
        x=270+(i%2)*460; y=190+(i//2)*310
        d.polygon([(x-160,y-105),(x,y),(x-160,y+105)],fill=c,outline=(60,40,30),width=5)
        d.polygon([(x+160,y-105),(x,y),(x+160,y+105)],fill=c,outline=(60,40,30),width=5)
        d.ellipse([x-45,y-45,x+45,y+45],fill=c,outline=(60,40,30),width=5)
    return im
RIB=ribbons(); RIBD=dog(RIB)
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def ct(d,cx,y,t,s,c="white"):
    d.text((cx,y),t,font=f(s),fill=c,anchor="mm",stroke_width=4,stroke_fill=(0,0,0))
def tag(d,x,y,lab,dg):
    w=d.textlength(lab,font=f(40))+56
    d.rounded_rectangle([x-w/2,y-34,x+w/2,y+34],20,fill=Y if dg else CR); d.text((x,y),lab,font=f(40),fill=BG,anchor="mm")
def ribbon(d,cx,y,text,size=58):
    w=d.textlength(text,font=f(size)); x0=cx-w/2-64; x1=cx+w/2+64; h=size+30
    d.polygon([(x0-50,y+18),(x0+20,y+18),(x0+20,y+h+18),(x0-50,y+h+18),(x0-28,y+h/2+18)],fill=(150,28,28))
    d.polygon([(x1-20,y+18),(x1+50,y+18),(x1+28,y+h/2+18),(x1+50,y+h+18),(x1-20,y+h+18)],fill=(150,28,28))
    d.rectangle([x0,y,x1,y+h],fill=(214,52,52)); d.text((cx,y+h/2),text,font=f(size),fill="white",anchor="mm")
IX,IY=40,470
def panel(fr,hum,dg,wipe,labels=True):
    """wipe: 0=all human,1=all dog (dog from right)"""
    x=int(S*(1-wipe)); im=hum.copy()
    if wipe>0: im.paste(dg.crop((x,0,S,S)),(x,0))
    fr.paste(im,(IX,IY)); d=ImageDraw.Draw(fr)
    if 0<wipe<1: d.rectangle([IX+x-4,IY,IX+x+4,IY+S],fill=Y)
    d.rounded_rectangle([IX-4,IY-4,IX+S+4,IY+S+4],24,outline=(90,70,60),width=6)
    if labels:
        if wipe<0.98: tag(d,IX+150,IY+60,"人の見え方",False)
        if wipe>0.02: tag(d,IX+S-150,IY+60,"犬の見え方",True)
    d.text((IX+S-14,IY+S-14),"模式図",font=f(30),fill=(255,255,255),anchor="rd",stroke_width=2,stroke_fill=(0,0,0))
def cap(d,small,big,note=None,note2=None):
    ct(d,540,250,small,54,Y); ct(d,540,355,big,80)
    if note: ct(d,540,1580,note,64,Y)
    if note2: ct(d,540,1680,note2,52)
def base(): return Image.new("RGB",(W,H),BG)
SC=[]
def sc(key,fn,pad=0.15,extra=0): SC.append((key,dur[key]+pad+extra,fn))
# title: human->dog wipe on top, title text
def f_t(t,T):
    fr=base(); hum=toys(1.5); panel(fr,hum,dog(hum),0.5*ease(t/0.9),labels=True)
    d=ImageDraw.Draw(fr); ribbon(d,540,150,"✂ 座学")
    ct(d,540,1555,"ワンコに見えている色",76); ct(d,540,1700,"犬の見る色の世界",120,Y)
    return fr
def f_a1(t,T):
    fr=base(); hum=toys(t); panel(fr,hum,None,0); cap(ImageDraw.Draw(fr),"芝生の上のおもちゃ","赤いボール、見えますか？","人には、よく見える")
    return fr
HUMF=toys(5); DOGF=dog(HUMF)
def f_a2(t,T):
    fr=base(); panel(fr,HUMF,DOGF,ease(t/1.2)); cap(ImageDraw.Draw(fr),"芝生の上のおもちゃ","ワンコの目で見ると…","赤は、芝生にまぎれる")
    return fr
def f_a3(t,T):
    fr=base(); panel(fr,HUMF,DOGF,1); d=ImageDraw.Draw(fr)
    p=0.5+0.5*math.sin(t*6)
    for i in (1,2):
        x,y=BALLS[i][1]; r=140+12*p
        d.ellipse([IX+x-r,IY+y-r,IX+x+r,IY+y+r],outline=Y,width=10)
    cap(d,"芝生の上のおもちゃ","青と黄色は、はっきり","見つけやすいのは 青と黄色")
    return fr
def f_b1(t,T):
    fr=base(); panel(fr,RIB,RIBD,0); cap(ImageDraw.Draw(fr),"リボンの色","赤・ピンク・緑は…","人には、ちがう色")
    return fr
def f_b2(t,T):
    fr=base(); panel(fr,RIB,RIBD,ease(t/1.2)); cap(ImageDraw.Draw(fr),"リボンの色","ワンコには、似た色に","青と黄色は 見分けやすい")
    return fr
def f_c(t,T):
    fr=base(); d=ImageDraw.Draw(fr); ct(d,540,380,"まとめ",64,Y)
    rows=[("ワンコに見えやすい","青・黄色",Y),("見分けにくい","赤・緑・ピンク・オレンジ",CR)]
    for i,(a,b,c) in enumerate(rows):
        k=ease((t-0.3-i*0.6)/0.4)
        if k<=0: continue
        y=560+i*330+int((1-k)*60); d.rounded_rectangle([80,y,1000,y+250],32,outline=c,width=7)
        d.text((540,y+72),a,font=f(50),fill=c,anchor="mm"); d.text((540,y+170),b,font=f(80 if i==0 else 66),fill="white",anchor="mm")
    if t>2.2: ct(d,540,1330,"おもちゃ・リボンは",62); ct(d,540,1430,"青か黄色を選ぶと見つけやすい",56,Y)
    if t>T-2.3: ct(d,540,1640,"保存して、見返してね",64)
    d.text((1040,1860),"@naohide_fujiwara",font=f(38),fill=(200,190,180),anchor="rm")
    return fr
sc("t",f_t,extra=0.3); sc("a1",f_a1,extra=0.4); sc("a2",f_a2,extra=0.2); sc("a3",f_a3); sc("b1",f_b1); sc("b2",f_b2,extra=0.2); sc("c",f_c,extra=0.8)
# audio
SR=24000; total=sum(T for _,T,_ in SC); aud=np.zeros(int((total+0.5)*SR),dtype=np.int16); t0=0
for k,T,_ in SC:
    w=wave.open(f'v_{k}.wav'); SRk=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16)
    assert SRk==SR; s=int((t0+0.06)*SR); aud[s:s+len(a)]=a[:len(aud)-s]; t0+=T
aud=aud[:int(total*SR)]
w=wave.open('voice.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(aud.tobytes()); w.close()
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','voice.wav',
 '-c:v','libx264','-preset','slow','-crf','16','-profile:v','high','-tune','animation','-pix_fmt','yuv420p','-x264-params','keyint=60:min-keyint=30',
 '-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart','dog_color_reel.mp4'],stdin=subprocess.PIPE)
for k,T,fn in SC:
    n=round(T*FPS)
    for i in range(n): p.stdin.write(np.asarray(fn(i/FPS,T)).tobytes())
p.stdin.close(); p.wait(); print('total',round(total,2))
