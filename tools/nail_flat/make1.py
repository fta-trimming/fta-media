from common import *
import json
W=json.load(open('win.json'))['2027-01-09']
S={i:(o,l) for i,o,l,_ in W}
T0=S[1][0]; T1=S[2][0]; L=S[1][1]
parts=[1.94,1.57,1.69,2.07,0.99]; k=L/sum(parts); B=[T0]
for p in parts: B.append(B[-1]+p*k)
GROUND=820
def _sprite():
    sp=Image.new("RGBA",(640,760),(0,0,0,0)); d=ImageDraw.Draw(sp); ox,oy=300,640
    d.rounded_rectangle([ox-70,0,ox+70,oy-90],50,fill=TOE)                        # leg
    d.ellipse([ox-150,oy-190,ox+150,oy-10],fill=TOE,outline=TOE_D,width=6)        # foot
    for i,cx in enumerate((ox+40,ox+100,ox+140)):
        d.ellipse([cx-55,oy-120,cx+45,oy-10],fill=TOE,outline=TOE_D,width=5)       # toes
    d.rounded_rectangle([ox-90,oy-30,ox+70,oy+6],18,fill=PAD)                     # pad
    for i,(cx,cy) in enumerate(((ox+75,oy-55),(ox+130,oy-60),(ox+175,oy-70))):
        d.polygon([(cx,cy-18),(cx+70,cy+20),(cx+92,cy+62),(cx+50,cy+30),(cx-2,cy+16)],fill=NAIL,outline=NAIL_O)
    return sp,(ox,oy)
SP,SPO=_sprite()
def paw(d,x,y,ang=0,claw_len=1.0,im=None):
    sp=SP.rotate(-ang,center=SPO,resample=Image.BICUBIC)
    im.alpha_composite(sp,(int(x-SPO[0]),int(y-SPO[1])))
def ground(d,y=GROUND,c=(170,140,105)):
    d.rectangle([20,y,PW-20,PH-20],fill=c)
def frame(t):
    im,d=card(); mk(d)
    if t<B[1]:   # scoop / dig
        lt=t-B[0]; ground(d,c=(160,125,90))
        d.ellipse([330,GROUND-40,700,GROUND+90],fill=(110,80,55))
        ph=(lt*2.2)%1; dx=-80*math.sin(ph*math.pi*2); dy=-60*abs(math.cos(ph*math.pi))
        paw(d,im=im,x=520+dx,y=GROUND-10+dy,ang=-20+30*math.sin(ph*6.28))
        for j in range(10):
            q=((lt*2.2+j/10)%1); x=620+q*280+j*6; y=GROUND-30-math.sin(q*math.pi)*200
            d.ellipse([x-12,y-12,x+12,y+12],fill=(120,90,60))
        label(d,PW/2,60,"穴掘りの スコップ")
    elif t<B[2]:  # spike running
        lt=t-B[1]; ground(d)
        for j in range(6):
            y=200+j*80; x=(900-((lt*900+j*130)%900)); d.line([(x,y),(x+120,y)],fill=(200,190,170),width=8)
        ph=(lt*3)%1; y=GROUND-6-max(0,math.sin(ph*6.28))*90
        paw(d,im=im,x=480,y=y,ang=8*math.sin(ph*6.28))
        if y>GROUND-20:
            for j in range(3): d.line([(570+j*25,GROUND),(560+j*25,GROUND+30)],fill=(110,80,55),width=8)
            label(d,640,GROUND+60,"ひっかけて すべらない",R,s=40)
        label(d,PW/2,60,"走るときの スパイク")
    elif t<B[3]:  # scratch
        lt=t-B[2]
        d.rounded_rectangle([140,180,560,900],60,fill=(240,210,170))
        for j in range(30): x=160+(j*37)%380; y=220+(j*53)%640; d.arc([x,y,x+40,y+40],200,320,fill=(215,170,120),width=4)
        ph=math.sin(lt*14); y=520+ph*150
        d.polygon([(760,y-40),(980,y-120),(990,y+20),(760,y+40)],fill=TOE)
        d.ellipse([560,y-70,780,y+70],fill=TOE,outline=TOE_D,width=5)
        for j in range(3):
            yy=y-40+j*40; d.polygon([(570,yy-8),(500,yy+6),(568,yy+14)],fill=NAIL,outline=NAIL_O)
        for j in range(3): d.line([(470,y-70+j*30-ph*20),(470,y-10+j*30-ph*20)],fill=(200,120,100),width=5)
        d.text((350,960),"からだ",font=f(40),fill=(150,110,80),anchor="mm")
        label(d,PW/2,60,"かゆい所を かく")
    elif t<B[4]:  # cushion landing
        lt=(t-B[3]); ground(d)
        ph=(lt*1.3)%1; h=max(0,1-ph*2.5); y=GROUND-6-h*h*420
        sq=0 if h>0 else max(0,1-(ph-0.4)*4)
        paw(d,im=im,x=500,y=y+sq*8)
        if h<=0 and sq>0:
            for r in (1,2,3):
                rr=r*50*(1+ (1-sq)); d.arc([500-rr,GROUND-rr*0.35,500+rr,GROUND+rr*0.35],180,360,fill=Y,width=8)
            label(d,640,GROUND+60,"肉球の衝撃を やわらげる",R,s=38)
        label(d,PW/2,60,"肉球の クッション")
    else:  # summary 4
        lt=t-B[4]
        names=["スコップ","スパイク","かく","クッション"]
        for i,n in enumerate(names):
            kk=ease((lt-i*0.15)/0.3); x=60+(i%2)*450; y=180+(i//2)*420
            if kk<=0: continue
            d.rounded_rectangle([x,y+(1-kk)*40,x+430,y+380+(1-kk)*40],30,fill=(255,255,255),outline=(201,168,106),width=5)
            d.ellipse([x+30,y+30,x+110,y+110],fill=Y); d.text((x+70,y+70),str(i+1),font=f(56),fill=BR,anchor="mm")
            d.text((x+215,y+220),n,font=f(70),fill=BR,anchor="mm")
        label(d,PW/2,60,"爪の役割は 4つ")
    return im
if __name__=='__main__':
    import sys
    ts=[B[0]+0.5,B[0]+1.2,B[1]+0.4,B[1]+1.0,B[2]+0.5,B[3]+0.5,B[3]+1.2,B[4]+1.5]
    ims=[frame(t).resize((250,270)) for t in ts]
    s=Image.new('RGB',(1000,540),(60,60,60)); [s.paste(m,((i%4)*250,(i//4)*270),m) for i,m in enumerate(ims)]; s.save('chk1.png')
