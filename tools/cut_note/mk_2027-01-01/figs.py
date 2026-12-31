import json,os
from PIL import Image
from playwright.sync_api import sync_playwright
D=os.getcwd();LM=json.load(open('lm.json'));os.makedirs('out',exist_ok=True)
def crop(src,box,dst): Image.open(src).convert('RGB').crop(box).save('c/'+dst)
crop('g/a_10.png',(40,560,840,1560),'p2.png');crop('g/b_27.png',(80,560,880,1560),'p3.png');crop('c/f_30.5.png',(0,575,860,1650),'p4.png')
for i in (1,3,4): Image.open(f'c/real_{i}.jpg').save(f'c/p_real{i}.png')
K='#231a17';Y='#f6d77a';C='#f3ede3'
def dash(pts,lab,x,y): # 0-100 x 0-125
    d='M'+' L'.join(f'{a},{b}' for a,b in pts)
    return f'<svg class="ov" viewBox="0 0 100 125"><path d="{d}" fill="none" stroke="{K}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#ffd84a" stroke-width="1.2" stroke-dasharray="3 2"/></svg><div class="yl" style="left:{x}%;top:{y}%">{lab}</div>'
OFF={'膝':(15,-7),'飛節':(-13,-7),'足先':(20,6),'肘':(15,-6),'手根球':(17,4)}
def lms(n):
    o='<svg class="ov" viewBox="0 0 100 125">';t=''
    for k,(x,y) in LM[n].items():
        dx,dy=OFF[k]
        if n=='d_ffront' and k=='足先': dx,dy=-15,7
        X,Yy=x+dx,y+dy
        o+=f'<path d="M{x},{y*1.25} L{X},{Yy*1.25}" stroke="#fff" stroke-width=".5"/><circle cx="{x}" cy="{y*1.25}" r="1.3" fill="#fff"/>'
        t+=f'<div class="lm" style="left:{X}%;top:{Yy}%">{k}</div>'
    return o+'</svg>'+t
LEG={'all':[('#1a6fb5','10mm しっかり'),('#c0a81a','16mm しっかり'),('#a8a078','16mm 流す（浮かせる）')],'r':[('#c0a81a','16mm しっかり当てる')],'f':[('#a8a078','16mm 流す（浮かせる）')],'ff':[('#e8c39a','13mm 流す（浮かせる）')]}
def fig(i,no,t,ph,lab,d3,leg,note,mark=''):
    lg=''.join(f'<span><i style="background:{a}"></i>{b}</span>' for a,b in LEG[leg])
    return f'<div class="fig" id="f{i}"><div class="hd"><span class="no">{no}</span><b>{t}</b></div><div class="row"><div class="pan"><img src="c/{ph}">{mark}<div class="lb">実際｜{lab}</div></div><div class="pan"><img src="c/{d3}.png">{lms(d3)}<div class="lb">3D（模式図）</div></div></div><div class="leg">{lg}<span>⇩ 動かす向き</span></div><div class="nt">{note}</div></div>'
F=[fig(1,'3D','しっかり当てる所と、流す所','p_real3.png','アタッチメントで刈った後','d_all','all','ひざから下は、前も後ろも<b>同じ16mm</b>。ちがうのは<b>当て方</b>です。',
   dash([(26,60),(17,80),(13,95),(16,102)],'後ろ側＝しっかり',3,40)+dash([(54,54),(50,75),(43,92),(36,103)],'前側＝浮かせて',56,62)),
 fig(2,'①','後ろ側：16mmを、しっかり当てる','p2.png','後ろ側を刈った後','d_rear','r','ひざから下の後ろ側は、<b>しっかり当てて</b>刈ります。',
   dash([(42,48),(36,64),(30,80),(28,94)],'後ろ側＝黄色の線',3,40)),
 fig(3,'②','前側：16mmを、浮かせて流す','p3.png','前側を刈った後','d_front','f','<b>足先まで浮かせて</b>流す。足先の毛が残って、ふっくらします。',
   dash([(66,29),(61,52),(59,72),(55,90)],'前側＝黄色の線',60,62)),
 fig(4,'③','前肢の前側：13mmでも、浮かせて流す','p4.png','前側を刈った後','d_ffront','ff','赤い線＝浮かせずに刈ったとき。白い点線＝<b>浮かせて刈ったとき</b>。'),
 f'<div class="fig" id="f5"><div class="hd"><span class="no">★</span><b>刈る前 → 仕上がり</b></div><div class="row"><div class="pan"><img src="c/p_real1.png"><div class="lb">刈る前</div></div><div class="pan"><img src="c/p_real4.png"><div class="lb y">仕上がり</div></div></div><div class="nt">後ろはしっかり、前は浮かせて。最後に<b>出ている毛だけ</b>切る。</div></div>']
TH=f'<div id="th"><div class="l"><span class="tag">アタッチメントカット</span><h1>同じ<em>16mm</em>でも<br>当て方で<br>長さが変わる</h1><p>しっかり当てる／浮かせて流す</p></div><div class="r"><div class="ph"><img src="c/p_real1.png"><span>BEFORE</span></div><div class="ph"><img src="c/p_real4.png"><span class="y">AFTER</span></div></div></div>'
CSS=f'''*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:"Noto Sans CJK JP";color:{K};background:#fff}}
.fig{{width:900px;background:{C};padding:24px 26px 24px}}.hd{{display:flex;align-items:center;gap:14px;margin-bottom:16px;font-size:35px;font-weight:900}}
.no{{display:inline-flex;min-width:52px;height:52px;padding:0 10px;border-radius:26px;background:{K};color:{Y};align-items:center;justify-content:center;font-size:27px;font-weight:900}}
.row{{display:flex;gap:16px}}.pan{{position:relative;width:416px;height:520px;border-radius:18px;overflow:hidden;background:#000}}.pan img{{width:100%;height:100%;object-fit:cover;display:block}}
.ov{{position:absolute;inset:0;width:100%;height:100%}}.yl{{position:absolute;background:#ffd84a;color:{K};font-weight:900;font-size:20px;padding:3px 10px;border-radius:8px;white-space:nowrap}}
.lm{{position:absolute;transform:translate(-50%,-50%);background:#fff;color:{K};font-weight:900;font-size:19px;padding:1px 11px;border-radius:7px;white-space:nowrap}}
.lb{{position:absolute;left:12px;top:12px;background:{K};color:#fff;font-weight:700;font-size:21px;padding:5px 13px;border-radius:10px}}.lb.y{{background:{Y};color:{K}}}
.nt{{margin-top:14px;font-size:27px;font-weight:700;line-height:1.5}}.nt b{{background:linear-gradient(transparent 60%,{Y} 60%)}}
.leg{{margin-top:14px;display:flex;flex-wrap:wrap;gap:6px 22px;font-size:21px;font-weight:700}}.leg span{{display:flex;align-items:center;gap:8px}}.leg i{{width:24px;height:24px;border-radius:6px}}
#th{{width:1280px;height:670px;background:{K};display:flex;align-items:center;padding:0 48px 0 60px}}#th .l{{color:#fff;flex:1}}#th .tag{{background:{Y};color:{K};font-weight:900;font-size:30px;padding:6px 20px;border-radius:9px}}
#th h1{{font-size:72px;line-height:1.24;margin:28px 0 22px;font-weight:900}}#th em{{font-style:normal;color:{Y}}}#th p{{font-size:32px;font-weight:700;color:#e9dccb}}
#th .r{{display:flex;gap:16px}}#th .ph{{position:relative;width:290px;height:500px;border-radius:18px;overflow:hidden}}#th .ph img{{width:100%;height:100%;object-fit:cover;object-position:38% 60%}}#th .ph span{{position:absolute;left:0;top:0;background:#fff;color:{K};font-weight:900;font-size:27px;padding:5px 18px;border-radius:0 0 16px 0}}#th .ph .y{{background:{Y}}}'''
open('figs.html','w').write(f'<meta charset=utf-8><style>{CSS}</style>{TH}{"".join(F)}')
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1300,'height':900},device_scale_factor=2);pg.goto(f'file://{D}/figs.html');pg.wait_for_timeout(500)
    for i,n in [('th','00')]+[(f'f{k}',f'0{k}') for k in range(1,6)]:
        pg.locator('#'+i).screenshot(path=f'out/{n}.png');m=Image.open(f'out/{n}.png').convert('RGB');m.save(f'out/note_0101cut_{n}.jpg',quality=95,subsampling=0);print(n,m.size,os.path.getsize(f'out/note_0101cut_{n}.jpg'))
W=Image.new('RGB',(2000,1500),'white')
for i in range(6):
    m=Image.open(f'out/0{i}.png').convert('RGB');m.thumbnail((655,740));W.paste(m,((i%3)*665,(i//3)*750))
W.save('f/check.jpg',quality=92)
