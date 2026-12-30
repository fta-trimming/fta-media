# 見やすい矢印：黄色の太い線＋こげ茶のふち。座標は元動画のピクセル。at＝出はじめ(0〜1)
import os
from playwright.sync_api import sync_playwright
Y='#ffd84a';K='#231a17'
A={
'02':('1_36',[('pin',(745,800),0),('tag',(900,700),'ひざ',0),('arrow',[(540,420),(610,610),(705,760)],.25),('tag',(400,560),'10mm',.55)]),
'04':('2_1',[('arrow',[(345,760),(280,1050),(310,1330)],0),('tag',(300,1450),'後ろ側は しっかり',.5)]),
'05':('2_32',[('arrow',[(735,700),(720,1000),(655,1320)],0),('tag',(840,1080),'浮かせて',.5),('tag',(640,1460),'足先まで',.6)]),
}
def path(p): (a,b),(c,d),(e,f)=p if len(p)==3 else (p[0],((p[0][0]+p[1][0])/2,(p[0][1]+p[1][1])/2),p[1]); cx,cy=2*c-(a+e)/2,2*d-(b+f)/2; return f'M{a},{b} Q{cx},{cy} {e},{f}',(cx,cy)
import math
def head(tip,frm,op,s=62):
    an=math.atan2(tip[1]-frm[1],tip[0]-frm[0]); pt=lambda r,o:(tip[0]+r*math.cos(an+o),tip[1]+r*math.sin(an+o))
    q=[pt(s*.45,0),pt(s*.95,2.55),pt(s*.95,-2.55)]
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in q)}" fill="{Y}" stroke="{K}" stroke-width="9" stroke-linejoin="round" paint-order="stroke" opacity="{op}"/>'
def svg(k,t,tags=True):  # t 0..1
    o=''
    for el in A[k][1]:
        if el[0]=='tag' and not tags: continue
        at=el[-1]; u=max(0,min(1,(t-at)/.3)); e=1-(1-u)**3
        if u<=0: continue
        if el[0] in('arrow','arrow2','dash'):
            d,c=path(el[1])
            if el[0]=='dash': o+=f'<g opacity="{e}" fill="none"><path d="{d}" stroke="{K}" stroke-width="20" stroke-linecap="round"/><path d="{d}" stroke="#fff" stroke-width="9" stroke-dasharray="26 18"/></g>'; continue
            dd=f'pathLength="100" stroke-dasharray="{100*e:.1f} 200"'
            o+=f'<path d="{d}" fill="none" stroke="{K}" stroke-width="36" stroke-linecap="round" {dd}/>'
            hs=1 if e>.9 else 0
            if el[0]=='arrow2': o+=head(el[1][0],c,hs)
            o+=head(el[1][-1],c,hs)
            o+=f'<path d="{d}" fill="none" stroke="{Y}" stroke-width="20" stroke-linecap="round" {dd}/>'
        elif el[0]=='pin':
            x,y=el[1]; o+=f'<g opacity="{e}"><circle cx="{x}" cy="{y}" r="34" fill="none" stroke="{K}" stroke-width="20"/><circle cx="{x}" cy="{y}" r="34" fill="none" stroke="#fff" stroke-width="10"/><circle cx="{x}" cy="{y}" r="12" fill="#fff" stroke="{K}" stroke-width="5"/></g>'
        else:
            x,y=el[1]; w=len(el[2].replace(' ',''))*50+el[2].count(' ')*14+48; x=max(w/2+20,min(1060-w/2,x))
            o+=f'<g opacity="{e}"><rect x="{x-w/2}" y="{y-42}" width="{w}" height="84" rx="20" fill="{K}"/><text x="{x}" y="{y+17}" font-size="50" font-weight="900" font-family="Noto Sans CJK JP" fill="#ffd84a" text-anchor="middle">{el[2]}</text></g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" style="position:absolute;left:0;top:0">{o}</svg>'
def still(k): n=A[k][0]; return f'g_{n[1:]}.png' if n[0]=='g' else f'cand/{n}.png'
if __name__=='__main__':
    D='file://'+os.getcwd()+'/'
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
        for k in A:
            for tg,nm in ((True,'an'),(False,'nt')):
             sv=svg(k,1,tg)
             if not tg: sv=sv.replace('stroke-width="36"','stroke-width="52"').replace('stroke-width="20" stroke-linecap="round" pathL','stroke-width="32" stroke-linecap="round" pathL')
             open('x.html','w').write(f'<meta charset=utf-8><body style="margin:0;background:url({D}{still(k)})">{sv}'); pg.goto(D+'x.html'); pg.wait_for_timeout(150); pg.screenshot(path=f'{nm}_{k}.png'); pg.screenshot(path=f'{nm}_{k}.jpg',type='jpeg',quality=93)
