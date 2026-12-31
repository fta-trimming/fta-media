from PIL import Image, ImageDraw, ImageFont
import numpy as np, json, wave, subprocess, math
FPS=30; W,H=1080,1920; SS=2
F="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"; FC={}
def f(s):
    if s not in FC: FC[s]=ImageFont.truetype(F,s)
    return FC[s]
BG=(35,26,23); Y=(246,215,122); CR=(243,237,227)
WET=(110,72,45); DRY=(232,182,120); SKIN=(244,200,180)
dur=json.load(open('dur.json'))
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def ct(d,cx,y,t,s,c="white",sw=4):
    d.text((cx,y),t,font=f(s),fill=c,anchor="mm",stroke_width=sw,stroke_fill=(0,0,0))
def ribbon(d,cx,y,text,size=58):
    w=d.textlength(text,font=f(size)); x0=cx-w/2-64; x1=cx+w/2+64; h=size+30
    d.polygon([(x0-50,y+18),(x0+20,y+18),(x0+20,y+h+18),(x0-50,y+h+18),(x0-28,y+h/2+18)],fill=(150,28,28))
    d.polygon([(x1-20,y+18),(x1+50,y+18),(x1+28,y+h/2+18),(x1+50,y+h+18),(x1-20,y+h+18)],fill=(150,28,28))
    d.rectangle([x0,y,x1,y+h],fill=(214,52,52)); d.text((cx,y+h/2),text,font=f(size),fill="white",anchor="mm")
def cap(d,small,big1,big2=None,key=None):
    d.rounded_rectangle([540-170,170,540+170,232],22,fill=Y); d.text((540,201),small,font=f(38),fill=BG,anchor="mm")
    ct(d,540,320,big1,74); 
    if big2: ct(d,540,415,big2,74,Y)
def note(d,t,c=Y):
    w=d.textlength(t,font=f(56))+90
    d.rounded_rectangle([540-w/2,1560,540+w/2,1680],30,fill=(20,14,12),outline=c,width=5)
    d.text((540,1620),t,font=f(56),fill=c,anchor="mm")
# ---- hair panel (drawn at panel coords, panel = 1000x1000 at (40,480)) ----
PX,PY,PS=40,480,1000
ROOTS=np.arange(300,800,16); SKY=880; L=560
rng=np.random.default_rng(1); PH=rng.uniform(0,6.28,len(ROOTS)); LJ=rng.uniform(0.9,1.05,len(ROOTS))
def dryer(d,blow,t):
    # body
    d.rounded_rectangle([20,330,230,470],60,fill=(250,250,248),outline=(60,50,45),width=6)
    d.rectangle([220,365,300,435],fill=(235,235,232),outline=(60,50,45),width=6)
    d.rounded_rectangle([95,450,160,640],24,fill=(250,250,248),outline=(60,50,45),width=6)
    if blow:
        for k in range(6):
            ph=(t*1.6+k/6)%1; x=310+ph*650; yy=330+k*30+math.sin(ph*6+k)*18
            a=int(255*(1-ph))
            d.line([(x,yy),(x+80,yy+6)],fill=(120,180,230),width=8)
            d.polygon([(x+80,yy-8),(x+110,yy+8),(x+80,yy+22)],fill=(120,180,230))
def hair(d,t,wind,dryfrac,comb=None,straight=0.0):
    """dryfrac: portion from tip that is dry (0..1). comb: y position fraction from root (0..1) or None"""
    for i,(rx,ph,lj) in enumerate(zip(ROOTS,PH,LJ)):
        n=28; pts=[]
        for j in range(n+1):
            s=j/n
            bend=wind*(s**1.6)*260*(1+0.35*math.sin(t*9+ph+s*4))
            st=straight
            if comb is not None and s<comb: st=max(st,1.0)
            bend*= (1-st*0.85)
            x=rx+bend; y=SKY-s*L*lj*(1-0.25*abs(wind)*(s**2)*(1-st))
            # wet clumping: pull toward group centre
            if s< 1-dryfrac:
                gc=300+round((rx-300)/64)*64+bend
                x=x+(gc-x)*0.55
            else:
                x+=math.sin(i*1.7+j*2.3+t*14)*6*(1-st*0.6)
            pts.append((x,y))
        for j in range(n):
            s=j/n; wet=s<1-dryfrac
            d.line([pts[j],pts[j+1]],fill=WET if wet else DRY,width=7 if wet else 5)
    if dryfrac<0.95:
        # water drops near roots
        for k in range(10):
            x=320+k*50; y=SKY-40-((k*37)%120)
            d.ellipse([x-9,y-12,x+9,y+12],fill=(140,200,240),outline=(80,130,180),width=2)
    if comb is not None:
        cy=SKY-comb*L
        # slicker: pad + bent pins + handle
        d.line([(900,cy-20),(1010,cy-120)],fill=(70,55,50),width=26)
        d.rounded_rectangle([250,cy-38,910,cy+4],14,fill=(205,92,70),outline=(70,45,40),width=5)
        for x in range(262,900,11):
            d.line([(x,cy+4),(x,cy+30),(x+7,cy+40)],fill=(150,150,155),width=3)
        d.text((580,cy-17),"スリッカー",font=f(30),fill="white",anchor="mm")

def panel(draw_fn):
    im=Image.new("RGB",(PS,PS),CR); d=ImageDraw.Draw(im)
    d.rectangle([0,SKY,PS,PS],fill=SKIN); d.line([(0,SKY),(PS,SKY)],fill=(200,150,130),width=6)
    d.text((90,SKY+60),"皮ふ",font=f(40),fill=(150,100,80),anchor="mm")
    draw_fn(d); return im
def put(fr,im):
    fr.paste(im,(PX,PY)); d=ImageDraw.Draw(fr)
    d.rounded_rectangle([PX-4,PY-4,PX+PS+4,PY+PS+4],28,outline=(90,70,60),width=6)
    d.text((PX+PS-16,PY+PS-14),"模式図",font=f(30),fill=(150,120,100),anchor="rd")
def label(d,x,y,t,c,fc=(255,255,255)):
    w=d.textlength(t,font=f(40))+40; d.rounded_rectangle([x-w/2,y-32,x+w/2,y+32],18,fill=c); d.text((x,y),t,font=f(40),fill=fc,anchor="mm")
def base(): return Image.new("RGB",(W,H),BG)
SC=[]
def sc(k,fn,extra=0.3): SC.append((k,dur[k]+0.12+extra,fn))
def f_t(t,T):
    fr=base()
    im=panel(lambda d:(dryer(d,True,t),hair(d,t,1.0,0.5)))
    put(fr,im); d=ImageDraw.Draw(fr)
    ribbon(d,540,170,"✂ 座学")
    ct(d,540,1560,"トイプードルのブロー",76); ct(d,540,1700,"乾く瞬間で決まる",112,Y)
    return fr
def f_a(t,T):
    fr=base(); df=min(0.8,0.05+t/T*1.0)
    im=panel(lambda d:(dryer(d,True,t),hair(d,t,1.0,df),label(d,760,SKY-L-30,"毛先：乾いた",(200,140,60)),label(d,560,SKY-80,"根元：ぬれて束のまま",WET)))
    put(fr,im); d=ImageDraw.Draw(fr); cap(d,"ブローの基本","毛は","毛先から乾く"); note(d,"根元は まだぬれている")
    return fr
def f_b(t,T):
    fr=base(); c=ease((t-0.8)/(T-1.2))*0.95
    im=panel(lambda d:(dryer(d,True,t),hair(d,t,1.0,0.8,comb=c if t>0.6 else None)))
    put(fr,im); d=ImageDraw.Draw(fr); cap(d,"ブローの基本","乾く寸前に","スリッカーで伸ばす")
    note(d,"毛先がほぐれ始めたら" if t<1.8 else "スリッカーで ゆっくり伸ばす")
    return fr
# hydrogen bond close-up
def strand(d,t,bend,rungs_on,wet,kink=0.0):
    # draw a thick hair (two rails) along curve x = cx + bend*sin(...)
    n=40; pts=[]
    for j in range(n+1):
        s=j/n; y=SKY-40-s*760; x=500+bend*math.sin(s*math.pi*1.0)*260+kink*math.sin(s*math.pi*4)*56
        pts.append((x,y))
    left=[];right=[]
    for j,(x,y) in enumerate(pts):
        if j<n: dx=pts[j+1][0]-x; dy=pts[j+1][1]-y
        nn=math.hypot(dx,dy); nx,ny=-dy/nn,dx/nn
        left.append((x+nx*40,y+ny*40)); right.append((x-nx*40,y-ny*40))
    d.polygon(left+right[::-1],fill=(250,235,210))
    d.line(left,fill=WET,width=10); d.line(right,fill=WET,width=10)
    for j in range(3,n,5):
        a,b=left[j],right[j]; mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
        if rungs_on>0.5:
            d.line([a,b],fill=(214,52,52),width=14)
        else:
            d.line([a,((a[0]*2+mx)/3,(a[1]*2+my)/3)],fill=(214,52,52),width=14)
            d.line([b,((b[0]*2+mx)/3,(b[1]*2+my)/3)],fill=(214,52,52),width=14)
    if wet:
        for k in range(6):
            x=430+(k%3)*70; y=300+k*110
            d.ellipse([x-12,y-15,x+12,y+15],fill=(140,200,240),outline=(80,130,180),width=2)
def f_c1(t,T):
    fr=base(); im=panel(lambda d:(strand(d,t,0,1,False),label(d,820,300,"留め具",(214,52,52))))
    put(fr,im); d=ImageDraw.Draw(fr); cap(d,"毛の中の しくみ","水素結合","＝毛の中の留め具")
    note(d,"水素結合（すいそけつごう）")
    return fr
def spanel(fn):
    im=Image.new("RGB",(PS,PS),CR); d=ImageDraw.Draw(im); fn(d); return im
def f_c2(t,T):
    fr=base(); d=ImageDraw.Draw(fr); A=2.0
    if t<A:
        im=panel(lambda d:(strand(d,t,0,0,True,kink=0.8),label(d,800,300,"ぬれると 外れる",(80,130,180))))
        put(fr,im); d=ImageDraw.Draw(fr); cap(d,"毛の中の しくみ","ぬれると外れて","乾くと形が決まる"); note(d,"ぬれると 外れる")
        return fr
    tt=t-A; k=ease((tt-0.5)/1.6); lock=tt>2.6
    L1=spanel(lambda d:strand(d,t,0,1 if tt>1.4 else 0,tt<1.2,kink=0.8)).resize((490,490))
    R1=spanel(lambda d:strand(d,t,0,1 if lock else 0,not lock and tt<2.2,kink=0.8*(1-k))).resize((490,490))
    for x0,im,c,a,b,on in ((40,L1,(214,52,52),"何もしないと","縮れたまま つながる",tt>1.4),(550,R1,(70,160,90),"伸ばしながら乾かすと","まっすぐ つながる",lock)):
        fr.paste(im,(x0,560)); d.rounded_rectangle([x0-3,557,x0+493,1053],22,outline=c,width=6)
        d.text((x0+245,520),a,font=f(42),fill="white",anchor="mm")
        if on: d.rounded_rectangle([x0+20,1080,x0+470,1160],20,fill=c); d.text((x0+245,1120),b,font=f(40),fill="white",anchor="mm")
        if x0==550 and not lock and tt>0.4:
            d.text((x0+245,1000),"スリッカーで伸ばす",font=f(36),fill=(70,45,40),anchor="mm")
    d.text((1040,1200),"模式図",font=f(30),fill=(200,190,180),anchor="rm")
    cap(d,"毛の中の しくみ","乾くと","その時の形でかかる")
    note(d,"何もしなければ 縮れたまま" if tt<2.6 else "伸ばせば まっすぐのまま")
    return fr
def f_d(t,T):
    fr=base(); d=ImageDraw.Draw(fr); ct(d,540,260,"まとめ",64,Y)
    for i,(mk,c,a,b,st,dfr) in enumerate([("×",(214,52,52),"乾いてから伸ばす","形が残りにくい",0.0,1.0),("○",(70,160,90),"乾く寸前に","スリッカーで伸ばす",1.0,1.0)]):
        k=ease((t-0.2-i*1.8)/0.4)
        if k<=0: continue
        x0=40+i*520; y0=420
        sub=Image.new("RGB",(PS,PS),CR); sd=ImageDraw.Draw(sub)
        sd.rectangle([0,SKY,PS,PS],fill=SKIN)
        hair(sd,t,0.0 if i==1 else 0.55,dfr,straight=st)
        sub=sub.resize((500,500)); fr.paste(sub,(x0,y0+int((1-k)*40)))
        d.rounded_rectangle([x0,y0,x0+500,y0+500],24,outline=c,width=8)
        d.ellipse([x0+20,y0+20,x0+120,y0+120],fill=c); d.text((x0+70,y0+70),mk,font=f(70),fill="white",anchor="mm")
        d.text((x0+250,y0+580),a,font=f(48),fill="white",anchor="mm"); d.text((x0+250,y0+650),b,font=f(48),fill=c if i==0 else Y,anchor="mm")
    if t>T-2.4: ct(d,540,1250,"保存して、",64); ct(d,540,1350,"次のブローで試してね",64,Y)
    d.text((1040,1860),"@naohide_fujiwara",font=f(36),fill=(200,190,180),anchor="rm")
    d.text((1040,400),"模式図",font=f(30),fill=(200,190,180),anchor="rm")
    return fr
sc("t",f_t,0.3); sc("a",f_a); sc("b",f_b,0.4); sc("c1",f_c1); sc("c2",f_c2,0.8); sc("d",f_d,0.8)
SR=24000; total=sum(T for _,T,_ in SC); aud=np.zeros(int((total+0.5)*SR),dtype=np.int16); t0=0
for k,T,_ in SC:
    w=wave.open(f'v_{k}.wav'); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16)
    s=int((t0+0.06)*SR); aud[s:s+len(a)]=a; t0+=T
aud=aud[:int(total*SR)]
w=wave.open('voice.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(aud.tobytes()); w.close()
import sys
only=sys.argv[1] if len(sys.argv)>1 else None
if only=='chk':
    t0=0; ims=[]
    for k,T,fn in SC:
        for fr_ in (0.3,0.75): ims.append(fn(T*fr_,T).resize((270,480)))
    s=Image.new('RGB',(270*6,480*2)); [s.paste(m,((i%6)*270,(i//6)*480)) for i,m in enumerate(ims)]; s.save('chk.png'); sys.exit()
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','voice.wav',
 '-c:v','libx264','-preset','slow','-crf','16','-profile:v','high','-tune','animation','-pix_fmt','yuv420p','-x264-params','keyint=60:min-keyint=30',
 '-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart','blow_v2.mp4'],stdin=subprocess.PIPE)
for k,T,fn in SC:
    for i in range(round(T*FPS)): p.stdin.write(np.asarray(fn(i/FPS,T)).tobytes())
p.stdin.close(); p.wait(); print('total',round(total,2))
