# 12/12（土）出し直し note「トリミングサロンで時間が押した日は、仕上げを急がず、最初にのびた工程を見直す」
# 見出し画像 00（2000x1047 @1.28 → 2560x1340）と図 01〜03（1280x800 @2 → 2560x1600）
import pathlib, asyncio
from playwright.async_api import async_playwright

HERE = pathlib.Path(__file__).parent
DOG = (HERE / '../../tools/salon_tiktok/schna/schna.svg').resolve().read_text()
DOG = DOG.replace("width='520' height='540'", "width='100%' height='100%'")

G1, G2, LG, Y, INK, SUB = '#24402f', '#3d6b4f', '#e8f2ec', '#f6d77a', '#1d2b22', '#4b5a50'
FONT = "'Noto Sans CJK JP','Noto Sans JP',sans-serif"
BASE = f"""<style>*{{margin:0;padding:0;box-sizing:border-box}}body{{font-family:{FONT};}}</style>"""

CLOCK = f"""<svg viewBox='0 0 200 200' width='100%' height='100%'>
<circle cx='100' cy='100' r='88' fill='#fff' stroke='{Y}' stroke-width='12'/>
{''.join(f"<line x1='100' y1='22' x2='100' y2='36' stroke='{G1}' stroke-width='6' transform='rotate({i*30} 100 100)'/>" for i in range(12))}
<line x1='100' y1='100' x2='100' y2='52' stroke='{G1}' stroke-width='9' stroke-linecap='round' transform='rotate(15 100 100)'/>
<line x1='100' y1='100' x2='100' y2='34' stroke='{G2}' stroke-width='6' stroke-linecap='round' transform='rotate(190 100 100)'/>
<circle cx='100' cy='100' r='8' fill='{G1}'/></svg>"""

# ---------- 見出し画像 ----------
header = f"""<html><head>{BASE}</head><body style='width:2000px;height:1047px;background:{G1};position:relative;overflow:hidden'>
<div style='position:absolute;left:1000px;top:30px;width:1800px;height:1800px;border-radius:50%;background:#2d5341'></div>
<div style='position:absolute;left:88px;top:88px;background:{Y};color:{INK};font-size:58px;font-weight:900;padding:16px 46px;border-radius:12px;letter-spacing:6px'>トリミングサロンの時短</div>
<div style='position:absolute;left:88px;top:250px;color:#fff;font-size:92px;font-weight:900;line-height:1.32'>時間が押した日は、<br><span style='font-size:84px'>仕上げを急がず</span><br><span style='color:{Y};font-size:80px'>最初にのびた工程を見直す</span></div>
<div style='position:absolute;left:88px;top:742px;color:{Y};font-size:46px;font-weight:900;border-bottom:5px solid #5f9b74;padding-bottom:8px'>仕上げは、前ののびを引きずっているだけ</div>
<div style='position:absolute;left:88px;top:900px;color:#fff;font-size:38px'>藤原とりみんぐ堂｜藤原直英</div>
<div style='position:absolute;left:1560px;top:70px;width:300px;height:300px'>{CLOCK}</div>
<div style='position:absolute;left:1290px;top:380px;width:640px;height:640px'>{DOG}</div>
</body></html>"""

# ---------- 図1 ----------
PX = 5.4  # 1分あたりの幅
def seg(name, m, color, txtc='#fff'):
    return f"<div style='width:{m*PX}px;height:76px;background:{color};border-right:4px solid #fff;display:flex;flex-direction:column;align-items:center;justify-content:center;color:{txtc}'><div style='font-size:24px;font-weight:900;white-space:nowrap'>{name}</div><div style='font-size:22px'>{m}分</div></div>"
def line(label, segs, end):
    return f"""<div style='display:flex;align-items:center;margin-bottom:18px'><div style='width:90px;flex:none;font-size:28px;font-weight:900;color:{INK};white-space:nowrap'>{label}</div>
<div style='display:flex'>{segs}</div><div style='margin-left:14px;font-size:30px;font-weight:900;color:{INK}'>{end}</div></div>"""
plan = seg('シャンプー・ドライ',60,'#7fa58c')+seg('カット',80,G2)+seg('仕上げ',20,'#9aa59e')
act = seg('シャンプー・ドライ',65,'#7fa58c')+seg('カット',90,G2)+seg('仕上げ',20,'#9aa59e')
def plus(name, m, hl=False):
    bar = f"<div style='width:{max(m,0)*40}px;height:40px;background:{Y if hl else '#c9d6cd'};border-radius:8px'></div>" if m else ''
    return f"""<div style='display:flex;align-items:center;gap:20px;margin-bottom:10px'><div style='width:260px;font-size:28px;font-weight:{900 if hl else 700};color:{INK}'>{name}</div>{bar}
<div style='font-size:34px;font-weight:900;color:{INK if m else SUB}'>{'+'+str(m)+'分' if m else '予定どおり'}</div>{"<div style='background:"+Y+";color:"+INK+";font-size:24px;font-weight:900;padding:4px 16px;border-radius:10px'>ここでのびた</div>" if hl else ''}</div>"""
fig1 = f"""<html><head>{BASE}</head><body style='width:1280px;height:800px;background:{LG};padding:44px 50px'>
<div style='font-size:24px;color:{G2};font-weight:700'>図1</div>
<div style='font-size:46px;font-weight:900;color:{G1};margin:4px 0 20px'>仕上げで押して見えても、のびたのはカット</div>
<div style='background:#fff;border-radius:20px;padding:26px 30px 12px'>
<div style='font-size:24px;color:{SUB};margin-bottom:14px'>10:00に始める子・1頭160分（例）</div>
{line('予定',plan,'12:40')}
{line('実際',act,'12:55')}
</div>
<div style='background:#fff;border-radius:20px;padding:20px 30px 6px;margin-top:18px'>
<div style='font-size:24px;color:{SUB};margin-bottom:14px'>工程ごとに、のびた分</div>
{plus('シャンプー・ドライ',5)}
{plus('カット',10,True)}
{plus('仕上げ',0)}
</div>
<div style='font-size:22px;color:{SUB};margin-top:12px'>時刻・分数はすべて（例）。合わせて15分押したが、仕上げそのものは20分で予定どおり</div>
</body></html>"""

# ---------- 図2 ----------
def card(no, title, todo, color):
    return f"""<div style='flex:1;background:#fff;border:3px solid #d5e2da;border-radius:20px;padding:28px 26px'>
<div style='display:inline-block;background:{color};color:#fff;font-size:24px;font-weight:900;padding:6px 18px;border-radius:10px'>最初にのびたのが</div>
<div style='font-size:40px;font-weight:900;color:{INK};margin:18px 0 18px'>{no} {title}</div>
<div style='font-size:24px;color:{SUB};margin-bottom:8px'>次の日に見直すこと</div>
<div style='font-size:31px;font-weight:900;color:{G1};line-height:1.5'>{todo}</div></div>"""
fig2 = f"""<html><head>{BASE}</head><body style='width:1280px;height:800px;background:{LG};padding:44px 50px'>
<div style='font-size:24px;color:{G2};font-weight:700'>図2</div>
<div style='font-size:46px;font-weight:900;color:{G1};margin:4px 0 34px'>最初にのびた工程で、見直すことは決まる</div>
<div style='display:flex;gap:26px;height:560px'>
{card('①','シャンプー・<br>ドライ','使う道具を、手に取りやすい所に準備する。風が当たっている場所を意識する','#7fa58c')}
{card('②','カット<br>&nbsp;','完成の形を「このくらい」ではなく、アタッチメントのミリ数で決める',G2)}
{card('③','仕上げ<br>&nbsp;','仕上げで見る場所を、始める前に決めておく。「もう少し」を足さない','#9aa59e')}
</div>
</body></html>"""

# ---------- 図3 ----------
def step(n, t, s):
    return f"""<div style='display:flex;align-items:center;gap:30px;background:#fff;border-radius:20px;padding:26px 34px;margin-bottom:24px'>
<div style='width:84px;height:84px;border-radius:50%;background:{G1};color:{Y};font-size:46px;font-weight:900;display:flex;align-items:center;justify-content:center;flex:none'>{n}</div>
<div><div style='font-size:36px;font-weight:900;color:{INK}'>{t}</div><div style='font-size:25px;color:{SUB};margin-top:6px'>{s}</div></div></div>"""
fig3 = f"""<html><head>{BASE}</head><body style='width:1280px;height:800px;background:{LG};padding:44px 50px'>
<div style='font-size:24px;color:{G2};font-weight:700'>図3</div>
<div style='font-size:46px;font-weight:900;color:{G1};margin:4px 0 32px'>明日からの小さな一歩3つ</div>
{step(1,'少しのびた時点で、誰かに手伝ってもらう','「ドライを手伝いますね」と、工程の名前で声をかける')}
{step(2,'前の子が押したら、次の子は始めた時刻から考える','始まりがずれた分は、その子の工程ののびとは分けて見る')}
{step(3,'1日の終わりに「最初にのびた工程」を一言','次の日は、その工程のやり方だけ見直す')}
</body></html>"""

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        jobs = [('00_見出し画像', header, 2000, 1047, 1.28), ('01', fig1, 1280, 800, 2), ('02', fig2, 1280, 800, 2), ('03', fig3, 1280, 800, 2)]
        for name, html, w, h, s in jobs:
            pg = await b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=s)
            await pg.set_content(html)
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=str(HERE / f'{name}.png'))
            await pg.close()
        await b.close()
asyncio.run(main())
