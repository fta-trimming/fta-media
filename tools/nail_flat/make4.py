from nail4 import *
from shapely.geometry import LineString
import json
W=json.load(open('win.json'))['2027-01-16']
S={i:(o,l) for i,o,l,_ in W}
T0=S[1][0]; T1=S[5][0]
# step times (absolute)
a1,a2,a3,a4=S[1][0],S[2][0],S[3][0],S[4][0]
CY=702  # 12/31 藤原さん：赤線＝肉球の高さ（肉球の上の端）
from nail4 import CLAW
seg=CLAW.intersection(LineString([(0,CY),(1000,CY)])); xl,xr=seg.bounds[0],seg.bounds[2]
print('face',xl,xr)
steps=[
 dict(name=1,cut_t=a1+3.2,hp=box(-200,CY,1200,1400),vx=-60),
 dict(name=2,cut_t=a2+3.0,hp=hp_at((xl+26,CY+2),(xl-6,CY-30),(xl-5,CY+5)),vx=-120),
 dict(name=3,cut_t=a3+3.2,hp=hp_at((xr-14,CY+2),(xr+8,CY-16),(xr+5,CY+5)),vx=40),
 dict(name=4,cut_t=1e9,hp=box(0,0,1,1),file=14,f0=a4+0.8,f1=a4+5.2),
]
def frame(t):
    im,d=render(t,steps)
    # step specific overlays
    if a1<=t<a2:
        lt=t-a1
        if lt<3.2: 
            for x in range(80,740,40): d.line([(x,CY),(x+22,CY)],fill=R,width=6)
            d.line([(910,CY),(910,PADY)],fill=R,width=6); d.polygon([(898,CY+18),(922,CY+18),(910,CY)],fill=R); d.polygon([(898,PADY-18),(922,PADY-18),(910,PADY)],fill=R)
            label(d,760,CY-110,"肉球の高さ",R,s=44)
        if 1.6<lt<3.6:
            o=1-ease((lt-2.4)/0.8); clipper(d,(xl+xr)/2,CY,180,o)
    elif a2<=t<a3:
        lt=t-a2
        if lt<3.0:
            d.line([(xl+60,CY+34),(xl-40,CY-66)],fill=R,width=6)
            label(d,xl-70,CY-250,"90°",R,s=46)
        if 1.4<lt<3.4:
            o=1-ease((lt-2.2)/0.8); clipper(d,xl+10,CY-14,225,o)
    elif a3<=t<a4:
        lt=t-a3
        if lt<3.2: d.line([(xr-40,CY+26),(xr+40,CY-34)],fill=R,width=6)
        if 1.6<lt<3.6:
            o=1-ease((lt-2.4)/0.8); clipper(d,xr-4,CY-6,135,o)
    elif a4<=t<T1:
        lt=t-a4
        if 0.8<lt<5.4:
            ph=math.sin((lt-0.8)*9)
            file_tool(d,(xl+xr)/2+ph*30,CY+6,180)
            for k in range(8):
                pp=((lt*3+k/8)%1); x=(xl+xr)/2-20+k*8; d.ellipse([x-pp*60,CY+10+pp*60,x+7-pp*60,CY+17+pp*60],fill=(190,180,160))
        if lt>5.4: label(d,PW/2,PH-150,"まるくなった！",Y,BR)
    mk(d); return im
if __name__=='__main__':
    import sys
    if sys.argv[1]=='chk':
        ts=[a1+1,a1+2.6,a1+3.6,a2+2.6,a2+3.5,a3+3.5,a4+2,a4+6]
        ims=[frame(t).resize((250,270)) for t in ts]
        s=Image.new('RGB',(1000,540),(60,60,60)); [s.paste(m,((i%4)*250,(i//4)*270),m) for i,m in enumerate(ims)]; s.save('chk4.png')
