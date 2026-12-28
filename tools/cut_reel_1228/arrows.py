# 見やすい矢印：黄色の太い線＋こげ茶のふち。座標は元動画のピクセル。at＝出はじめ(0〜1)
import os
from playwright.sync_api import sync_playwright
Y='#ffd84a';K='#231a17'
A={ # still, 部品
'01':('1_6.0',[('arrow',[(405,880),(560,1130),(850,1335)],0),('tag',(300,1270),'なじませる',.5)]),
'02':('1_31.8',[('pin',(415,1010),0),('tag',(210,930),'タックアップ',0),('arrow',[(425,1050),(530,1360),(800,1615)],.3),('tag',(400,1500),'足先へ',.7)]),
'03':('1_58.6',[('dash',[(735,1640),(1040,1640)],0),('arrow',[(735,1640),(832,1543),(930,1445)],.3),('tag',(935,1710),'45度',.6)]),
'04':('1_74.8',[('dash',[(318,560),(345,1050),(480,1560)],0),('tag',(180,640),'骨格の軸',.1),('arrow',[(415,1330),(330,1330),(245,1330)],.4),('arrow',[(425,1330),(510,1330),(595,1330)],.4),('tag',(780,1330),'同じ太さ',.7)]),
'05':('1_113.0',[('pin',(290,905),0),('tag',(150,990),'ひじ',0),('pin',(745,860),.15),('tag',(850,770),'タックアップ',.15),('arrow2',[(325,955),(520,922),(715,889)],.4),('tag',(520,1030),'まっすぐ つなげる',.7)]),
'06':('g2_3.2',[('arrow',[(465,420),(532,920),(600,1420)],0),('tag',(300,1300),'アンダーラインと まっすぐ',.6)]),
'07':('2_94.5',[('arrow',[(490,640),(640,730),(800,665)],0),('tag',(640,810),'フチを整える',.5)]),
'08':('2_137.5',[('arrow',[(400,1090),(480,1095),(570,1105)],0),('arrow',[(990,1090),(920,1095),(845,1105)],0),('arrow',[(400,1290),(480,1290),(570,1285)],.15),('arrow',[(990,1290),(920,1290),(845,1285)],.15),('pin',(705,1170),.5),('tag',(705,1400),'まん中が いちばん高い',.6)]),
'09':('3_46.8',[('arrow',[(240,640),(330,530),(455,470)],0),('tag',(230,715),'目が見えるくらい',0),('arrow',[(950,1210),(880,1110),(790,1030)],.4),('tag',(880,1290),'ひげは 残す',.4)]),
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
