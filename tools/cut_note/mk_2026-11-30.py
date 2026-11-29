# 11/30 カットnote「耳の長さは、顎の位置で決める」の図（リールの動画がまだ無いので模式図）
import os, asyncio
from playwright.async_api import async_playwright
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__))
OUT = D + '/out_1130'

def face(ears='cut', w=420, h=440, line=True, left_done=True, right_done=True, show_cut=True, arrow=False):
    # 正面の顔（模式図）。顎の位置 y=330
    CH = 330
    def ear(side, done):
        x0 = 95 if side == 'L' else 325
        sgn = -1 if side == 'L' else 1
        bottom = CH if done else 400
        d = (f'M{x0},140 C{x0+sgn*-10},150 {x0+sgn*70},175 {x0+sgn*62},230 '
             f'L{x0+sgn*60},{bottom} Q{x0+sgn*20},{bottom+14} {x0+sgn*-22},{bottom} '
             f'L{x0+sgn*-28},200 Z')
        s = f'<path d="{d}" fill="#c9a77f" stroke="#8a6a46" stroke-width="3"/>'
        if show_cut and done:
            s += (f'<path d="M{x0+sgn*60},{CH} L{x0+sgn*60},400 Q{x0+sgn*20},414 {x0+sgn*-22},400 L{x0+sgn*-24},{CH} Z" '
                  f'fill="none" stroke="#9b8d7e" stroke-width="3" stroke-dasharray="8 7"/>')
        return s
    s = f'<svg viewBox="0 0 420 440" width="{w}" height="{h}">'
    s += ear('L', left_done) + ear('R', right_done)
    s += '<ellipse cx="210" cy="125" rx="118" ry="92" fill="#dcc09a" stroke="#8a6a46" stroke-width="3"/>'  # 頭
    s += '<ellipse cx="210" cy="215" rx="100" ry="95" fill="#e6cfad" stroke="#8a6a46" stroke-width="3"/>'  # 顔
    s += '<ellipse cx="210" cy="275" rx="66" ry="55" fill="#efdcbf" stroke="#8a6a46" stroke-width="3"/>'  # マズル
    s += '<circle cx="168" cy="200" r="11" fill="#2b211c"/><circle cx="252" cy="200" r="11" fill="#2b211c"/>'
    s += '<ellipse cx="210" cy="255" rx="17" ry="12" fill="#2b211c"/>'
    s += '<path d="M190,292 Q210,306 230,292" fill="none" stroke="#5a4535" stroke-width="3"/>'
    s += f'<circle cx="210" cy="{CH}" r="7" fill="#ffd400" stroke="#222" stroke-width="2"/>'
    if line:
        s += f'<line x1="10" y1="{CH}" x2="410" y2="{CH}" stroke="#ffd400" stroke-width="6" stroke-dasharray="16 10"/>'
    if arrow:
        s += '<path d="M120,425 Q210,445 300,425" fill="none" stroke="#2f5a40" stroke-width="6" marker-end="url(#ah)"/>'
        s += '<defs><marker id="ah" markerWidth="8" markerHeight="8" refX="5" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#2f5a40"/></marker></defs>'
    s += '</svg>'
    return s

def scissors(color='#2f5a40', teeth=False):
    t = ''
    if teeth:
        t = ''.join(f'<line x1="{60+i*9}" y1="58" x2="{60+i*9}" y2="70" stroke="{color}" stroke-width="3"/>' for i in range(14))
    return (f'<svg viewBox="0 0 220 130" width="220" height="130">'
            f'<circle cx="30" cy="40" r="20" fill="none" stroke="{color}" stroke-width="7"/>'
            f'<circle cx="30" cy="92" r="20" fill="none" stroke="{color}" stroke-width="7"/>'
            f'<path d="M48,48 L205,62 L52,72 Z" fill="{color}"/>'
            f'<path d="M48,84 L205,66 L52,60 Z" fill="{color}" opacity=".75"/>{t}</svg>')

def hd(no, name, chip=''):
    c = f'<span class="chip">{chip}</span>' if chip else ''
    return f'<div class="hd"><span class="no">{no}</span><b>{name}</b>{c}<span class="sm">模式図</span></div>'

F1 = f'''<div class="fig" id="f1">{hd('①','長さの目安は、顎の位置','基準')}
<div class="row"><div class="pan">{face(show_cut=True)}
<div class="tagy" style="top:318px">顎の位置</div><div class="tagg" style="top:372px;left:18px">ここから下を切る</div></div></div>
<div class="nt">顔を正面から見て、耳の先を<b>顎の位置</b>（黄色の線）に合わせます。</div></div>'''

F2 = f'''<div class="fig" id="f2">{hd('②','道具は、ブレンダーかストレート','一発で')}
<div class="row two">
 <div class="cmp ok"><div class="ct">○ ブレンダー／ストレート</div>{scissors('#2f5a40')}
  <div class="big">一発で<br>長さが決まる</div></div>
 <div class="cmp ng"><div class="ct">△ セニング系</div>{scissors('#9a8a78', teeth=True)}
  <div class="big gr">何回も切るので<br>時間がかかる</div></div>
</div>
<div class="nt">耳の長さは一発で決めたいので、<b>ブレンダーかストレート</b>から始めます。</div></div>'''

F3 = f'''<div class="fig" id="f3">{hd('③','反対の耳も、同じ顎の位置で','左右そろう')}
<div class="row"><div class="pan">{face(show_cut=False, arrow=True)}
<div class="tagy" style="top:318px">同じ線</div>
<div class="tagg" style="top:120px;left:14px">1 片耳</div><div class="tagg" style="top:120px;right:14px;left:auto">2 反対の耳</div></div></div>
<div class="nt">片耳を切ったら、反対の耳も<b>同じ顎の位置</b>で。左右の長さがそろいます。</div></div>'''

F4 = f'''<div class="fig" id="f4">{hd('④','基準を決めて、短時間で終える','ワンコのため')}
<div class="steps">
 <div class="st"><div class="ic">📏</div><b>基準を決める</b><span>顎の位置</span></div><div class="ar">▶</div>
 <div class="st"><div class="ic">✂︎</div><b>一発で切る</b><span>ブレンダー／ストレート</span></div><div class="ar">▶</div>
 <div class="st hi"><div class="ic">⏱</div><b>短時間で終わる</b><span>耳は敏感なところ</span></div>
</div>
<div class="nt">耳は敏感なところです。基準を決めておくと迷わず、サッと終えられます。</div></div>'''

TH = f'''<div id="th"><div class="l"><span class="tag">耳カット</span>
<h1>耳の長さは、<br>顎の位置で<br>決める</h1><p>ブレンダーかストレートで<br>一発で、左右をそろえる</p></div>
<div class="r">{face(w=520, h=545, show_cut=True)}<div class="ty">顎の位置</div></div></div>'''

CSS = '''*{box-sizing:border-box;margin:0;padding:0}
body{font-family:"Noto Sans CJK JP",sans-serif;background:#fff}
.fig{width:900px;background:#f6f3ec;padding:26px 28px 22px}
.hd{display:flex;align-items:center;gap:12px;margin-bottom:16px;font-size:30px;color:#223a2c}
.no{display:inline-flex;width:46px;height:46px;border-radius:50%;background:#2f5a40;color:#fff;align-items:center;justify-content:center;font-size:28px;font-weight:700}
.chip{color:#231a17;background:#f5d76e;font-weight:700;font-size:22px;padding:4px 14px;border-radius:20px}
.sm{margin-left:auto;font-size:18px;color:#8a7f72}
.row{display:flex;justify-content:center}
.pan{position:relative;width:844px;height:470px;border-radius:18px;background:#eee8dc;display:flex;justify-content:center;align-items:center}
.tagy{position:absolute;right:22px;background:#ffd400;color:#222;font-weight:700;font-size:22px;padding:4px 12px;border-radius:9px}
.tagg{position:absolute;background:#223a2c;color:#fff;font-weight:700;font-size:20px;padding:5px 12px;border-radius:9px}
.two{gap:16px}
.cmp{width:414px;height:400px;border-radius:18px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px}
.ok{background:#e5f4e4;border:4px solid #2f5a40}.ng{background:#eee8dc;border:4px solid #c9bfb2}
.ct{font-size:28px;font-weight:700;color:#223a2c}
.big{font-size:34px;font-weight:900;color:#2f5a40;text-align:center;line-height:1.35}.big.gr{color:#7a6e62}
.steps{display:flex;align-items:center;justify-content:center;gap:8px;height:330px;background:#eee8dc;border-radius:18px}
.st{width:240px;height:250px;background:#fff;border-radius:16px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;font-size:28px;color:#223a2c}
.st span{font-size:19px;color:#6b6157}.st.hi{background:#e5f4e4;border:4px solid #2f5a40}
.ic{font-size:56px}.ar{font-size:28px;color:#2f5a40}
.nt{margin-top:14px;font-size:25px;color:#333;font-weight:500;line-height:1.5}.nt b{color:#2f5a40}
#th{position:relative;width:1280px;height:670px;background:#231a17;display:flex;padding:56px 56px}
#th .l{width:600px;color:#fff;display:flex;flex-direction:column;justify-content:center}
#th .tag{align-self:flex-start;background:#f5d76e;color:#231a17;font-weight:700;font-size:26px;padding:6px 18px;border-radius:10px}
#th h1{font-size:66px;line-height:1.28;margin:24px 0 22px;font-weight:900}
#th p{font-size:30px;line-height:1.5;color:#e9dccb;font-weight:500}
#th .r{position:relative;margin-left:auto;width:540px;height:558px;background:#eee8dc;border-radius:22px;display:flex;align-items:center;justify-content:center}
#th .ty{position:absolute;right:14px;top:392px;background:#ffd400;color:#222;font-weight:700;font-size:24px;padding:4px 12px;border-radius:9px}
'''
HTML = f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{TH}{F1}{F2}{F3}{F4}</body></html>'
os.makedirs(OUT, exist_ok=True)
open(OUT + '/figs.html', 'w').write(HTML)

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(device_scale_factor=2, viewport={'width': 1400, 'height': 900})
        await pg.goto('file://' + OUT + '/figs.html'); await pg.wait_for_timeout(500)
        for i, n in [('th','00'),('f1','01'),('f2','02'),('f3','03'),('f4','04')]:
            await pg.locator(f'[id="{i}"]').screenshot(path=f'{OUT}/{n}.png')
        await b.close()
    for n in ['00','01','02','03','04']:
        im = Image.open(f'{OUT}/{n}.png').convert('RGB')
        im.save(f'{OUT}/note_{n}.jpg', quality=95, subsampling=0); print(n, im.size)
asyncio.run(main())
