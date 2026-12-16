# カット中心の座学（全部イラスト）の絵の部品。12/16「来週の分を先に作る」係が作成（前の scratchpad zg/ill.py が残っていないため作り直し）。
# 使い方: from ill import * → S(中身) で 900×900 の SVG になる。
import math
FUR='#e3a56c'; FUR2='#cf8c52'; DARK='#9a5f35'; SKIN='#f3cfa2'; INK='#2b1d16'; R='#d9402f'; G='#1f8a4c'; Y='#d99a00'; GR='#7a6a5a'; HAND='#f1c7a5'
def S(b): return f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 900 900'>{b}</svg>"
def t(x,y,s,size=40,col=INK,a='middle'): return f"<text x='{x}' y='{y}' font-size='{size}' font-weight='900' fill='{col}' text-anchor='{a}' font-family='Noto Sans CJK JP'>{s}</text>"
def box(x,y,w,h,fill='#fff',st='none',sw=0,r=24): return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{fill}' stroke='{st}' stroke-width='{sw}'/>"
def line(x1,y1,x2,y2,c=INK,w=8,d=''): return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{c}' stroke-width='{w}' stroke-linecap='round' stroke-dasharray='{d}'/>"
def arrow(x1,y1,x2,y2,c=G,w=12):
    a=math.atan2(y2-y1,x2-x1); L=34; p=[(x2,y2)]+[(x2-L*math.cos(a+q),y2-L*math.sin(a+q)) for q in (.5,-.5)]
    return line(x1,y1,x2-18*math.cos(a),y2-18*math.sin(a),c,w)+"<polygon points='"+' '.join(f'{u:.0f},{v:.0f}' for u,v in p)+f"' fill='{c}'/>"
def bubble(x,y,w,h,s,size=40,col=INK,st=INK,tail='l'):
    tx=x+70 if tail=='l' else x+w-70; dx=-30 if tail=='l' else 30
    return f"<polygon points='{tx-22},{y+h-4} {tx+22},{y+h-4} {tx+dx},{y+h+44}' fill='#fff' stroke='{st}' stroke-width='5'/>"+box(x,y,w,h,'#fff',st,5,34)+f"<rect x='{tx-19}' y='{y+h-9}' width='38' height='10' fill='#fff'/>"+t(x+w/2,y+h/2+size*.36,s,size,col)
def panels(a,b,ta,tb,hh=560):
    return box(20,40,415,hh,'#fff1ee',R,6)+box(465,40,415,hh,'#ecf6ef',G,6)+t(227,110,'✕ '+ta,40,R)+t(672,110,'○ '+tb,40,G)+a+b
def fluff(cx,cy,rx,ry,r,n,f): return ''.join(f"<circle cx='{cx+rx*math.cos(i/n*2*math.pi):.0f}' cy='{cy+ry*math.sin(i/n*2*math.pi):.0f}' r='{r}' fill='{f}'/>" for i in range(n))
def face(x,y,k,ears=(250,250),squint=False,line_y=None):
    """正面の顔。ears=左右の耳の長さ（目の高さから下へ）。"""
    s=f"<g transform='translate({x} {y}) scale({k})'>"
    s+=fluff(0,-30,180,165,58,20,FUR)+f"<ellipse cx='0' cy='-30' rx='195' ry='180' fill='{FUR}'/>"
    for sx,L in ((-1,ears[0]),(1,ears[1])): s+=f"<rect x='{sx*205-62}' y='-90' width='124' height='{L+90}' rx='60' fill='{DARK}'/>"
    s+=f"<ellipse cx='0' cy='75' rx='112' ry='84' fill='{SKIN}'/><ellipse cx='0' cy='42' rx='31' ry='23' fill='{INK}'/><path d='M0 65 v20 m0 0 q-22 20 -44 4 m44 -4 q22 20 44 4' fill='none' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>"
    for ex in (-88,88):
        s+= f"<path d='M{ex-30} -50 q30 22 60 0' fill='none' stroke='{INK}' stroke-width='10' stroke-linecap='round'/>" if squint else f"<circle cx='{ex}' cy='-50' r='28' fill='{INK}'/><circle cx='{ex+9}' cy='-59' r='8' fill='#fff'/>"
    return s+"</g>"
def legs_back(x,y,k,mode='ng'):
    """後ろから見た後肢2本。外側はきれい、ng=内側がボサボサ / ok=内側もきれい"""
    s=f"<g transform='translate({x} {y}) scale({k})'>"
    s+=fluff(0,-70,140,112,50,16,FUR)+f"<ellipse cx='0' cy='-60' rx='165' ry='140' fill='{FUR}'/>"+fluff(0,-178,30,28,34,8,FUR2)+f"<circle cx='0' cy='-178' r='44' fill='{FUR2}'/><path d='M0 -118 Q-8 -50 0 8' fill='none' stroke='{FUR2}' stroke-width='8' stroke-linecap='round'/>"
    for sx in (-1,1):
        s+=f"<path d='M{sx*165} 0 Q{sx*170} 180 {sx*150} 330 L{sx*52} 330 Q{sx*40} 160 {sx*18} 0z' fill='{FUR}'/><ellipse cx='{sx*101}' cy='338' rx='62' ry='28' fill='{FUR2}'/>"+''.join(line(sx*101+q,336,sx*101+q,358,DARK,5) for q in (-18,18))
        s+=f"<path d='M{sx*166} 10 Q{sx*172} 180 {sx*152} 322' fill='none' stroke='{G}' stroke-width='9' stroke-linecap='round'/>"
        if mode=='ng':
            for i in range(8):
                yy=50+i*35; xx=22+i*3.6; s+=f"<path d='M{sx*(xx+12)} {yy} l{-sx*34} {12 if i%2 else -8} M{sx*(xx+12)} {yy+14} l{-sx*26} 18' stroke='{DARK}' stroke-width='7' stroke-linecap='round' fill='none'/>"
        else: s+=f"<path d='M{sx*24} 30 Q{sx*42} 180 {sx*54} 322' fill='none' stroke='{G}' stroke-width='9' stroke-linecap='round'/>"
    return s+"</g>"
def scissor(x,y,rot=0,k=1,teeth=False,c='#8f9aa5'):
    b=''.join(line(90+i*17,-9,90+i*17,-24,c,5) for i in range(11)) if teeth else ''
    return f"<g transform='translate({x} {y}) rotate({rot}) scale({k})'><circle cx='-30' cy='-40' r='32' fill='none' stroke='{INK}' stroke-width='13'/><circle cx='-30' cy='40' r='32' fill='none' stroke='{INK}' stroke-width='13'/><polygon points='0,-26 290,4 290,12 -4,-10' fill='{c}'/><polygon points='0,26 290,-4 290,-12 -4,10' fill='#b9c2ca'/>{b}<circle cx='48' cy='0' r='9' fill='{INK}'/></g>"
def photo(x,y,w,h,inner,lab): return box(x,y,w,h,'#fff','#c9a86a',5,10)+inner+t(x+w/2,y+h-22,lab,32)
def bottle(x,y,k=1): return f"<g transform='translate({x} {y}) scale({k})'>"+box(0,60,130,210,'#6fa8c9','#3f7796',5,22)+box(40,10,50,54,'#3f7796','none',0,8)+box(16,0,90,22,'#3f7796','none',0,8)+box(16,120,98,80,'#fff','none',0,8)+t(65,172,'原液',34)+"</g>"
def dryer(x,y,rot=0,k=1): return f"<g transform='translate({x} {y}) rotate({rot}) scale({k})'>"+box(0,0,210,105,'#44607c','none',0,48)+box(-34,24,50,58,'#2f4358','none',0,10)+box(120,90,58,160,'#44607c','none',0,24)+''.join(f"<path d='M{-60} {22+i*30} q-30 -14 -60 0 t-60 0' fill='none' stroke='{R}' stroke-width='9' stroke-linecap='round'/>" for i in range(3))+"</g>"
def comb(x,y,rot=0,k=1): return f"<g transform='translate({x} {y}) rotate({rot}) scale({k})'>"+box(0,0,190,28,'#3d5a80','none',0,8)+''.join(box(8+i*18,24,7,62,'#8a939c','none',0,3) for i in range(10))+"</g>"
def burst(x,y,k=1): return f"<g transform='translate({x} {y}) scale({k})'><polygon points='{' '.join(f'{(44 if i%2 else 22)*math.cos(i*math.pi/8):.0f},{(44 if i%2 else 22)*math.sin(i*math.pi/8):.0f}' for i in range(16))}' fill='#ffd0c8' stroke='{R}' stroke-width='5'/></g>"
def finger(x,y,rot=0,k=1): return f"<g transform='translate({x} {y}) rotate({rot}) scale({k})'>"+box(0,0,250,62,HAND,'#b07a55',5,31)+f"<path d='M18 14 q-10 17 0 34 h26 q8 -17 0 -34z' fill='#fbe3d2'/></g>"
def table(y=690): return box(110,y,680,24,'#56606a','none',0,12)+box(410,y+24,80,60,'#8a939c','none',0,4)
def save(sub): return box(310,170,280,280,'#4a4f55','none',0,22)+box(365,170,170,110,'#cfd5da','none',0,6)+box(470,186,40,78,'#4a4f55','none',0,4)+box(355,320,190,130,'#fff','none',0,6)+t(450,580,'フォローは @naohide_fujiwara',46)+t(450,650,sub,34,GR)
