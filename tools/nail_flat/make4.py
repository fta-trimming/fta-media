from nail4 import *
from shapely.geometry import LineString
import json
W=json.load(open('win.json'))['2027-01-16']
S={i:(o,l) for i,o,l,_ in W}
T0=S[1][0]; T1=S[5][0]
# step times (absolute)
a1,a2,a3,a4=S[1][0],S[2][0],S[3][0],S[4][0]
PADH=702  # 肉球の高さ（肉球の上の端）＝赤の点線
TC=0.6   # 12/31 14:59 藤原さん「血管の少し手前まで切って」（pad3.mp4 の形）：クイックの先(t=0.5)の少し手前で、爪の向きに直角に切る
from nail4 import bez, band
P=bez(TC); x2,y2=bez(TC+0.01); x1,y1=bez(TC-0.01); tx,ty=x2-x1,y2-y1; tn=math.hypot(tx,ty); tx,ty=tx/tn,ty/tn; nx,ny=-ty,tx
wC=72+(6-72)*TC**1.3
C1=(P[0]+nx*wC,P[1]+ny*wC); C2=(P[0]-nx*wC,P[1]-ny*wC)   # 切り口の2つの角
CY=P[1]
HP1=band(TC,1.0,160,160)
def chop(C,toward):
    # 角Cを小さく落とす：Cから切り口ぞい 22px と、爪ぞい 22px の点を結ぶ線
    a=(C[0]+(P[0]-C[0])*0.38,C[1]+(P[1]-C[1])*0.38); b=(C[0]-tx*24,C[1]-ty*24)
    return hp_at(a,b,(C[0]+tx*6,C[1]+ty*6),r=40),a,b
H2,A2,B2=chop(C1,1); H3,A3,B3=chop(C2,-1)
steps=[
 dict(name=1,cut_t=a1+3.2,hp=HP1,vx=-60),
 dict(name=2,cut_t=a2+3.0,hp=H2,vx=-100),
 dict(name=3,cut_t=a3+3.2,hp=H3,vx=60),
 dict(name=4,cut_t=1e9,hp=box(0,0,1,1),file=12,f0=a4+0.8,f1=a4+5.2),
]
xl,xr=min(C1[0],C2[0]),max(C1[0],C2[0])
def frame(t):
    im,d=render(t,steps)
    # step specific overlays
    if a1<=t<a2:
        lt=t-a1
        # 肉球の高さ（赤の点線）はずっと出す
        for x in range(80,740,40): d.line([(x,PADH),(x+22,PADH)],fill=R,width=6)
        d.line([(910,PADH),(910,PADY)],fill=R,width=6); d.polygon([(898,PADH+18),(922,PADH+18),(910,PADH)],fill=R); d.polygon([(898,PADY-18),(922,PADY-18),(910,PADY)],fill=R)
        label(d,780,PADH-100,"肉球の高さ",R,s=40)
        if lt<3.2:
            e1=(C1[0]+nx*50,C1[1]+ny*50); e2=(C2[0]-nx*50,C2[1]-ny*50)
            d.line([e1,e2],fill=(240,180,30),width=9)
            label(d,150,CY-150,"ここを切る",Y,BR,s=40)
        if 1.6<lt<3.6:
            o=1-ease((lt-2.4)/0.8); clipper(d,P[0],P[1],math.degrees(math.atan2(-ny,-nx)),o)
        if lt>=3.6:
            bx=min(C1[0],C2[0])-30; by=max(C1[1],C2[1])
            d.line([(bx,by+6),(bx,PADH-8)],fill=BR,width=5); d.polygon([(bx-10,PADH-22),(bx+10,PADH-22),(bx,PADH-6)],fill=BR)
            label(d,300,PADH+40,"パッドより 少し短い",Y,BR,s=40)
    elif a2<=t<a3:
        lt=t-a2
        if lt<3.0:
            d.line([(A2[0]+(A2[0]-B2[0])*1.5,A2[1]+(A2[1]-B2[1])*1.5),(B2[0]-(A2[0]-B2[0])*1.5,B2[1]-(A2[1]-B2[1])*1.5)],fill=R,width=6)
            label(d,C1[0]-80,C1[1]-170,"90°",R,s=46)
        if 1.4<lt<3.4:
            o=1-ease((lt-2.2)/0.8); clipper(d,(A2[0]+B2[0])/2,(A2[1]+B2[1])/2,math.degrees(math.atan2(B2[1]-A2[1],B2[0]-A2[0]))+180,o)
    elif a3<=t<a4:
        lt=t-a3
        if lt<3.2: d.line([(A3[0]+(A3[0]-B3[0])*1.5,A3[1]+(A3[1]-B3[1])*1.5),(B3[0]-(A3[0]-B3[0])*1.5,B3[1]-(A3[1]-B3[1])*1.5)],fill=R,width=6)
        if 1.6<lt<3.6:
            o=1-ease((lt-2.4)/0.8); clipper(d,(A3[0]+B3[0])/2,(A3[1]+B3[1])/2,math.degrees(math.atan2(B3[1]-A3[1],B3[0]-A3[0])),o)
    elif a4<=t<T1:
        lt=t-a4
        if 0.8<lt<5.4:
            ph=math.sin((lt-0.8)*9)
            file_tool(d,P[0]-nx*0+ph*25*nx-tx*10,P[1]+ph*25*ny-ty*10+0,math.degrees(math.atan2(ny,nx)))
            for k in range(8):
                pp=((lt*3+k/8)%1); x=P[0]-20+k*6; d.ellipse([x-pp*40,P[1]+10+pp*90,x+7-pp*40,P[1]+17+pp*90],fill=(190,180,160))
        if lt>5.4: label(d,PW/2,PH-150,"まるくなった！",Y,BR)
    mk(d); return im
if __name__=='__main__':
    import sys
    if sys.argv[1]=='chk':
        ts=[a1+1,a1+2.6,a1+3.6,a2+2.6,a2+3.5,a3+3.5,a4+2,a4+6]
        ims=[frame(t).resize((250,270)) for t in ts]
        s=Image.new('RGB',(1000,540),(60,60,60)); [s.paste(m,((i%4)*250,(i//4)*270),m) for i,m in enumerate(ims)]; s.save('chk4.png')
