import re
from playwright.sync_api import sync_playwright
G,D,M,L,Y,BG='#24402f','#24402f','#3d6b4f','#e8f2ec','#f6d77a','#f4f1e6'
_d=re.sub(r'<!--.*?-->','',open('schna.svg').read());_d=re.sub(r'^<svg[^>]*>|</svg>\s*$','',_d.strip())
def dog(x,y,s=1,flip=False,gray=False,extra=''):
    b=_d
    if gray:
        b=re.sub(r"fill='#(?!000)[0-9a-f]+'","fill='#d9dbd6'",b);b=re.sub(r"stroke='#[0-9a-f]+'","stroke='#c3c6c0'",b);b=re.sub(r"<circle.*?/>|<ellipse cx='237.*?/>",'',b)
    t=f'translate({x},{y}) scale({s})'+(f' translate(640,0) scale(-1,1)' if flip else '')+' translate(-60,-40)' if not flip else f'translate({x+520*s},{y}) scale({-s},{s}) translate(-60,-40)'
    return f"<g transform='{t}'>{b}{extra}</g>"
def person(x,y,s=1,c=M,hair='#5b4636',apron=None,arm='',bun=False):
    a=f"<path d='M42 150 H158 V330 H42Z' fill='{apron}' stroke='{D}' stroke-width='6' stroke-linejoin='round'/>" if apron else ''
    b=f"<circle cx='100' cy='-6' r='24' fill='{hair}' stroke='{D}' stroke-width='6'/>" if bun else ''
    return f"""<g transform='translate({x},{y}) scale({s})'><ellipse cx='100' cy='402' rx='95' ry='12' opacity='.14'/>
<rect x='58' y='300' width='34' height='96' rx='12' fill='#4a5a50' stroke='{D}' stroke-width='6'/><rect x='108' y='300' width='34' height='96' rx='12' fill='#4a5a50' stroke='{D}' stroke-width='6'/>
<path d='M30 330 V170 Q30 112 100 112 T170 170 V330Z' fill='{c}' stroke='{D}' stroke-width='6' stroke-linejoin='round'/>{a}{arm}{b}
<circle cx='100' cy='62' r='56' fill='#f3d3b6' stroke='{D}' stroke-width='6'/><path d='M44 66 Q38 2 100 4 T156 66 Q140 34 100 36 T44 66Z' fill='{hair}' stroke='{D}' stroke-width='6' stroke-linejoin='round'/></g>"""
def txt(x,y,t,sz,c=D,a='middle',w=900): return f"<text x='{x}' y='{y}' font-size='{sz}' fill='{c}' text-anchor='{a}' font-weight='{w}'>{t}</text>"
def rr(x,y,w,h,r=24,f='#fff',s=D,sw=6,o=''): return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{f}' stroke='{s}' stroke-width='{sw}' {o}/>"
def cloud(x,y,w,h,f='#fff',tail=1):
    t=f"<circle cx='{x+w*(.5-.18*tail)}' cy='{y+h+26}' r='16' fill='{f}' stroke='{D}' stroke-width='6'/><circle cx='{x+w*(.5-.25*tail)}' cy='{y+h+62}' r='9' fill='{f}' stroke='{D}' stroke-width='6'/>"
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{h/2.2}' fill='{f}' stroke='{D}' stroke-width='6'/>{t}"
def shop(x,y,s,wall,roof,on=True):
    st=D if on else '#a9ada6'
    aw=''.join(f"<path d='M{i*56} 150 h56 v34 a28 28 0 0 1 -56 0Z' fill='{roof if i%2==0 else '#fff'}' stroke='{st}' stroke-width='5'/>" for i in range(6))
    return f"""<g transform='translate({x},{y}) scale({s})'><rect x='14' y='30' width='308' height='380' rx='10' fill='{wall}' stroke='{st}' stroke-width='6'/>{aw}
<rect x='190' y='250' width='96' height='160' rx='8' fill='{'#b98a5a' if on else '#d0d2cc'}' stroke='{st}' stroke-width='6'/><circle cx='206' cy='335' r='6' fill='{st}'/>
<rect x='44' y='246' width='118' height='96' rx='8' fill='{'#cfe6ee' if on else '#e6e8e3'}' stroke='{st}' stroke-width='6'/><path d='M103 246V342M44 294H162' stroke='{st}' stroke-width='5'/></g>"""
def arrow(x,y,l=90): return f"<path d='M{x} {y}h{l}m-34 -30l34 30l-34 30' fill='none' stroke='{M}' stroke-width='14' stroke-linecap='round' stroke-linejoin='round'/>"
def star(x,y,r,f=Y):
    import math
    p=' '.join(f"{x+(r if i%2==0 else r*.45)*math.sin(i*math.pi/5):.1f},{y-(r if i%2==0 else r*.45)*math.cos(i*math.pi/5):.1f}" for i in range(10))
    return f"<polygon points='{p}' fill='{f}' stroke='{D}' stroke-width='6' stroke-linejoin='round'/>"
def heart(x,y,s,f='#e9897e'): return f"<path transform='translate({x},{y}) scale({s})' d='M0 30C-50 -5 -28 -42 0 -18C28 -42 50 -5 0 30Z' fill='{f}' stroke='{D}' stroke-width='{6/s}'/>"
def title(ls,hl=None):
    o='';y=120
    for i,l in enumerate(ls):
        if i==hl: o+=f"<rect x='76' y='{y-26}' width='{len(l)*76+8}' height='38' fill='{Y}'/>"
        o+=txt(80,y,l,76,a='start');y+=104
    return o
def shoot(figs,pre):
    with sync_playwright() as p:
        b=p.chromium.launch()
        for n,(h,body) in figs.items():
            pg=b.new_page(viewport={'width':1800,'height':h},device_scale_factor=2 if 1800<2000 else 1)
            pg.set_content(f"<body style='margin:0'><svg xmlns='http://www.w3.org/2000/svg' width='1800' height='{h}' font-family='Noto Sans CJK JP'><rect width='1800' height='{h}' fill='{BG}'/>{body}</svg>");pg.screenshot(path=f'{pre}_{n}.png');pg.close()
        b.close()
