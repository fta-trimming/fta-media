# 前肢の3D（模式図）：右が前。八角の柱を上から下へ。面ごとに色
import math
K='#231a17';Y='#f6d77a'
RING=[(0,1.18,.98,.10),(.18,1.08,.94,.05),(.40,.98,.9,0),(.62,.98,.9,0),(.82,1.02,.94,.02),(.95,1.0,.92,.04),(1,.86,.8,.05)]
def pt(u,a,ring):
    _,rx,rz,ox=ring; x=rx*math.cos(a)*1.25+ox; z=rz*math.sin(a); y=-u*5.6
    yaw=math.radians(YAW); X=x*math.cos(yaw)-z*math.sin(yaw); Z=x*math.sin(yaw)+z*math.cos(yaw)
    p=math.radians(12); Y2=y*math.cos(p)-Z*math.sin(p)*-1*-1; D=Z*math.cos(p)+y*math.sin(p)
    return X,Y2,Z
def svg(w,h,yaw,lab,hl):
    global YAW; YAW=yaw; N=16; out=[]; sc=h/7.4; cx=w*.5; cy=h*.14
    for i in range(len(RING)-1):
        for j in range(N):
            a0=2*math.pi*j/N;a1=2*math.pi*(j+1)/N; am=(a0+a1)/2
            P=[pt(RING[i][0],a0,RING[i]),pt(RING[i][0],a1,RING[i]),pt(RING[i+1][0],a1,RING[i+1]),pt(RING[i+1][0],a0,RING[i+1])]
            z=sum(p[2] for p in P)/4; nx=math.cos(am);nz=math.sin(am); y=math.radians(yaw); nzz=nx*math.sin(y)+nz*math.cos(y); nxx=nx*math.cos(y)-nz*math.sin(y)
            if nzz<-0.02: continue
            side='F' if nx>0.35 else 'B' if nx<-0.35 else 'M'
            base={'F':(201,183,120),'B':(214,160,22),'M':(122,110,104)}[side] if side in hl or side=='M' else (122,110,104)
            l=.55+.45*max(0,nzz*.75+.35*-nxx*-1*.3+.15); l=min(1.08,l+.12)
            c='#%02x%02x%02x'%tuple(min(255,int(v*l)) for v in base)
            out.append((z,f'<polygon points="{" ".join(f"{cx+p[0]*sc:.1f},{cy-p[1]*sc:.1f}" for p in P)}" fill="{c}" stroke="#2c2521" stroke-opacity=".35" stroke-width="2"/>'))
    out.sort(key=lambda t:t[0]); s=''.join(o for _,o in out)
    def P2(u,deg):
        r=min(RING,key=lambda q:abs(q[0]-u)); q=pt(u,math.radians(deg),r); return cx+q[0]*sc,cy-q[1]*sc
    for u,deg,t,tx,ty in lab:
        x,y=P2(u,deg); X=w*tx;Yy=h*ty; ww=len(t)*34+36
        s+=f'<line x1="{x}" y1="{y}" x2="{X}" y2="{Yy}" stroke="#fff" stroke-width="4"/><circle cx="{x}" cy="{y}" r="9" fill="#fff"/><rect x="{X-ww/2}" y="{Yy-28}" width="{ww}" height="56" rx="12" fill="#fff"/><text x="{X}" y="{Yy+12}" font-size="34" font-weight="900" text-anchor="middle" fill="{K}">{t}</text>'
    for side,deg in (('B',158),('F',28)):
        if side in hl:
            for u0,u1 in ((.12,.3),(.42,.6),(.72,.9)):
                x0,y0=P2(u0,deg);x1,y1=P2(u1,deg); x0=x1=(x0+x1)/2
                s+=f'<path d="M{x0},{y0} L{x1},{y1-16}" stroke="#fff" stroke-width="9" stroke-linecap="round"/><polygon points="{x1-17},{y1-20} {x1+17},{y1-20} {x1},{y1+10}" fill="#fff"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="background:#0b1220;border-radius:20px;font-family:Noto Sans CJK JP">{s}</svg>'
