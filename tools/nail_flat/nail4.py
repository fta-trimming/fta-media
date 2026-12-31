from common import *
from shapely.geometry import Polygon, LineString, Point, box
from shapely import affinity
import numpy as np
# claw: centerline from base (640,420) curving down-left to tip
def bez(t,P0=(620,560),P1=(260,470),P2=(250,855)):
    return ((1-t)**2*P0[0]+2*(1-t)*t*P1[0]+t*t*P2[0],(1-t)**2*P0[1]+2*(1-t)*t*P1[1]+t*t*P2[1])
def band(t0,t1,w0,w1,n=60):
    L=[];Rr=[]
    for i in range(n+1):
        t=t0+(t1-t0)*i/n; x,y=bez(t); x2,y2=bez(min(1,t+0.01)); x1,y1=bez(max(0,t-0.01))
        dx,dy=x2-x1,y2-y1; m=math.hypot(dx,dy); nx,ny=-dy/m,dx/m
        u=(t-t0)/(t1-t0); w=w0+(w1-w0)*u**1.3
        L.append((x+nx*w,y+ny*w)); Rr.append((x-nx*w,y-ny*w))
    return Polygon(L+Rr[::-1]).buffer(0)
def claw_poly(): return band(0,1,72,6)
def quick_poly(): return band(0,0.5,28,4)
CLAW=claw_poly(); QK=quick_poly()
PADY=860  # pad bottom = ground
CUT1=box(-100,PADY-10,1100,1200)   # below pad height (parallel cut)
def hp_at(p1,p2,pt,r=45):
    h=halfplane(p1,p2,1)
    h=h if h.contains(Point(pt)) else halfplane(p1,p2,-1)
    return h.intersection(Point(pt).buffer(r))
def halfplane(p1,p2,side=1):
    # polygon covering one side of line p1-p2
    (x1,y1),(x2,y2)=p1,p2; dx,dy=x2-x1,y2-y1; n=math.hypot(dx,dy); dx,dy=dx/n,dy/n; nx,ny=-dy*side,dx*side
    big=3000
    return Polygon([(x1-dx*big,y1-dy*big),(x2+dx*big,y2+dy*big),(x2+dx*big+nx*big,y2+dy*big+ny*big),(x1-dx*big+nx*big,y1-dy*big+ny*big)])
def draw_poly(d,p,fill,outline,width=6):
    if p.is_empty: return
    geoms=[p] if p.geom_type=='Polygon' else list(p.geoms)
    for g in geoms:
        if g.geom_type!='Polygon': continue
        d.polygon(list(g.exterior.coords),fill=fill,outline=outline,width=width)
PADB=712   # 肉球の下の端（足を少し上げて、地面から浮かせる）
def scene_base(d):
    d.rectangle([30,PADY,PW-30,PADY+8],fill=(200,185,160))
    d.rounded_rectangle([620,-40,980,460],120,fill=TOE)                      # 足
    d.rounded_rectangle([600,560,890,PADB],70,fill=PAD)                      # 肉球（指の下のクッション）
    d.ellipse([540,290,920,672],fill=TOE,outline=TOE_D,width=6)              # 指
    d.arc([640,PADB-60,850,PADB-14],20,160,fill=(105,88,80),width=5)              # 肉球のふち
def clipper(d,cx,cy,ang,open_):
    # simple guillotine-like scissors: two blades rotating around pivot
    for sgn in (1,-1):
        a=math.radians(ang+sgn*open_*18)
        pts=[(cx,cy),(cx+math.cos(a)*260,cy+math.sin(a)*260)]
        d.line(pts,fill=(150,150,158),width=18)
        b=math.radians(ang+180-sgn*open_*18)
        d.line([(cx,cy),(cx+math.cos(b)*230,cy+math.sin(b)*230)],fill=(40,55,80),width=28)
    d.ellipse([cx-12,cy-12,cx+12,cy+12],fill=(90,90,95))
def file_tool(d,cx,cy,ang):
    a=math.radians(ang); ux,uy=math.cos(a),math.sin(a)
    d.line([(cx-ux*170,cy-uy*170),(cx+ux*60,cy+uy*60)],fill=(200,160,110),width=22)
    d.line([(cx+ux*60,cy+uy*60),(cx+ux*200,cy+uy*200)],fill=(40,55,80),width=30)
class Nail:
    def __init__(s): s.p=CLAW; s.falling=[]
    def cut(s,hp,t0,vx):
        piece=s.p.intersection(hp); s.p=s.p.difference(hp)
        s.falling.append((piece,t0,vx))
def render(t,steps,cap_fn=None):
    im,d=card(); scene_base(d)
    N=Nail(); actions=[]
    # apply cuts that have happened by time t
    for st in steps:
        if t>=st['cut_t']: N.cut(st['hp'],st['cut_t'],st.get('vx',-40))
    p=N.p
    sm=0
    for st in steps:
        if st.get('file') and t>=st['f0']:
            k=ease((t-st['f0'])/(st['f1']-st['f0'])); sm=k*st['file']
    if sm>0: p=p.buffer(-sm,join_style=1).buffer(sm,join_style=1)
    draw_poly(d,p,NAIL,NAIL_O,6)
    draw_poly(d,QK.intersection(p),QUICK,(180,60,45),3)
    for piece,t0,vx in N.falling:
        dt=t-t0
        if dt>1.6: continue
        g=affinity.translate(affinity.rotate(piece,dt*120,origin='centroid'),vx*dt,600*dt*dt+40*dt)
        draw_poly(d,g,(246,215,122),NAIL_O,5)
    # redraw toe front over nail base
    d.ellipse([560,310,900,662],fill=TOE)
    return im,d
