# 12/11 カットnote「トイプードルのマッシュ」の図：左＝実際の写真（その場所を刈った後）、右＝3D（マッシュの形・その工程の場所だけ光る）
import os, asyncio
from playwright.async_api import async_playwright
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__)); S = D + '/sel'; OUT = D + '/out'; os.makedirs(OUT, exist_ok=True)
C = {'2': '#ef4f86', '6': '#4b3ff0', '13': '#f39a1e', '25': '#29b6f6'}

def ell(cx, cy, rx, ry, lab, lx, ly):
    return (f'<svg class="ov" viewBox="0 0 100 125" preserveAspectRatio="none"><ellipse cx="{cx}" cy="{cy*1.25}" rx="{rx}" ry="{ry*1.25}" '
            f'fill="none" stroke="#ffd400" stroke-width="1.1" stroke-dasharray="3 2"/></svg><div class="yl" style="left:{lx}%;top:{ly}%">{lab}</div>')

def fig(fid, no, name, mm, photo, after, d3, note, mark=''):
    col = C[mm]
    return f'''<div class="fig" id="{fid}"><div class="hd"><span class="no">{no}</span><b>{name}</b><span class="mm" style="background:{col}">{mm}mm</span></div>
<div class="row"><div class="pan"><img src="sel/{photo}.png">{mark}<div class="lb">実際｜{after}を刈った後</div></div>
<div class="pan d3"><img src="sel/{d3}.png"><div class="lb">3D｜光っている所＝{mm}mm</div><div class="sm">模式図</div></div></div>
<div class="nt">{note}</div></div>'''

F = [
 fig('f1', '①', 'ストップ周り・リップ', '2', 'p1', 'ストップ周り・リップ', 's1', '目頭のあたり（ストップ周り）と口のまわりは、<b>2mm</b>で短く。顔がすっきり見えます。'),
 fig('f2', '②', '頭頂部', '25', 'p2', '頭頂部', 's2', '頭のてっぺんは<b>25mm</b>。マッシュの、大きめの頂点になります。',
     ell(50, 37, 44, 12, '頭頂部＝黄色の線', 44, 91)),
 fig('f3', '③', 'ネック', '13', 'p3', 'ネック', 's3', '首まわりは<b>13mm</b>。バリカンを上から下へ向けて刈ります。',
     ell(55, 76, 36, 10, 'ネック＝黄色の線', 30, 91)),
 fig('f4', '④', 'あご下', '6', 'p4', 'あご下', 's4', 'あご下は<b>6mm</b>。マッシュのあご下を短く。',
     ell(55, 64, 30, 10, 'あご下＝黄色の線', 28, 85)),
 fig('f5', '⑤', 'マズル・あご下サイド', '13', 'p5', 'マズル・あご下サイド', 's5', 'マズルのあご下サイドは<b>13mm</b>。輪郭ができます。'),
 fig('f6', '⑥', '目の上', '6', 'p6', '目の上', 's6', '目の上は<b>6mm</b>。目にかからない長さにします。'),
]
LEG = ''.join(f'<span><i style="background:{C[m]}"></i>{m}mm　{t}</span>' for m, t in
              [('2', 'ストップ周り・リップ'), ('6', '目の上・あご下'), ('13', 'ネック・マズル・あご下サイド'), ('25', '頭頂部')])
F7 = f'''<div class="fig" id="f7"><div class="hd"><span class="no">✂</span><b>ハサミで仕上げ</b><span class="mm" style="background:#c9a227">ハサミ</span></div>
<div class="row"><div class="pan"><img src="sel/p7.png"><div class="lb">実際｜ハサミで仕上げた後</div></div>
<div class="pan d3"><img src="sel/all.png"><div class="lb">3D｜全体のミリ数</div><div class="sm">模式図</div></div></div>
<div class="leg">{LEG}</div>
<div class="nt">目にかかる毛 → マズルは真ん中から分けてコーミング → あご下から切り上げ（幅は目じりが目安）→ 最後にバランス。</div></div>'''
F8 = f'''<div class="fig" id="f8"><div class="hd"><span class="no">★</span><b>刈る前 → 仕上がり</b></div>
<div class="row"><div class="pan"><img src="sel/bf.png"><div class="lb dk">刈る前</div></div>
<div class="pan"><img src="sel/p7.png"><div class="lb or">仕上がり</div></div></div>
<div class="nt">場所ごとにミリ数を決めて、アタッチメントで刈る。ハサミは、出ている毛をそろえるだけです。</div></div>'''
TH = '''<div id="th"><div class="l"><span class="tag">アタッチメントカット</span>
<h1><small>トイプードルの</small><br>マッシュ</h1><p>マズル13mm<br>場所ごとにミリ数を決める</p></div>
<div class="r"><div class="ph"><img src="sel/bf.png"><span class="b1">BEFORE</span></div><div class="ph"><img src="sel/p7.png"><span class="b2">AFTER</span></div></div></div>'''
CSS = '''*{box-sizing:border-box;margin:0;padding:0}
body{font-family:"Noto Sans CJK JP",sans-serif;background:#fff}
.fig{width:900px;background:#f6f3ec;padding:24px 26px 22px}
.hd{display:flex;align-items:center;gap:12px;margin-bottom:14px;font-size:32px;color:#231a17}
.no{display:inline-flex;width:48px;height:48px;border-radius:50%;background:#6b4f8a;color:#fff;align-items:center;justify-content:center;font-size:28px;font-weight:700}
.mm{color:#fff;font-weight:900;font-size:26px;padding:3px 16px;border-radius:22px}
.row{display:flex;gap:16px}
.pan{position:relative;width:416px;height:520px;border-radius:18px;overflow:hidden;background:#f3ede3}
.pan img{width:100%;height:100%;object-fit:cover;display:block}
.pan.d3{border:3px solid #e2d8c8}
.ov{position:absolute;inset:0;width:100%;height:100%}
.yl{position:absolute;background:#ffd400;color:#222;font-weight:900;font-size:21px;padding:3px 10px;border-radius:8px;white-space:nowrap}
.lb{position:absolute;left:12px;top:12px;background:rgba(35,26,23,.86);color:#fff;font-weight:700;font-size:20px;padding:5px 12px;border-radius:10px}
.lb.dk{background:#231a17;font-size:26px}.lb.or{background:#f08c28;font-size:26px}
.sm{position:absolute;right:12px;bottom:10px;font-size:16px;color:#8a7f72}
.nt{margin-top:14px;font-size:25px;color:#333;font-weight:500;line-height:1.5}.nt b{color:#6b4f8a}
.leg{margin-top:14px;display:flex;flex-wrap:wrap;gap:8px 20px;font-size:21px;color:#231a17;font-weight:700}
.leg span{display:flex;align-items:center;gap:8px}.leg i{width:24px;height:24px;border-radius:6px;display:inline-block}
#th{width:1280px;height:670px;background:#231a17;display:flex;padding:48px 52px;gap:30px}
#th .l{width:560px;color:#fff;display:flex;flex-direction:column;justify-content:center}
#th .tag{align-self:flex-start;background:#f5d76e;color:#231a17;font-weight:700;font-size:28px;padding:6px 18px;border-radius:10px}
#th h1{font-size:84px;line-height:1.2;margin:26px 0 24px;font-weight:900}
#th h1 small{font-size:52px;font-weight:900}
#th p{font-size:34px;line-height:1.5;color:#e9dccb;font-weight:700}
#th .r{display:flex;gap:16px;margin-left:auto}
#th .ph{position:relative;width:300px;height:574px;border-radius:20px;overflow:hidden}
#th .ph img{width:100%;height:100%;object-fit:cover}
#th .b1,#th .b2{position:absolute;left:50%;transform:translateX(-50%);top:14px;font-weight:900;font-size:26px;padding:4px 16px;border-radius:10px;color:#fff;background:#231a17;border:2px solid #fff}
#th .b2{background:#f08c28;border-color:#f08c28}
'''
HTML = f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{TH}{"".join(F)}{F7}{F8}</body></html>'
open(D + '/figs.html', 'w').write(HTML)
IDS = [('th', '00')] + [(f'f{i}', f'{i:02d}') for i in range(1, 9)]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(device_scale_factor=2, viewport={'width': 1400, 'height': 900})
        await pg.goto('file://' + D + '/figs.html'); await pg.wait_for_timeout(600)
        for i, n in IDS:
            await pg.locator(f'[id="{i}"]').screenshot(path=f'{OUT}/{n}.png')
        await b.close()
    for _, n in IDS:
        im = Image.open(f'{OUT}/{n}.png').convert('RGB')
        im.save(f'{OUT}/note_{n}.jpg', quality=95, subsampling=0); print(n, im.size)
asyncio.run(main())
