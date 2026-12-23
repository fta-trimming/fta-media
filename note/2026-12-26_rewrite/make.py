# 12/26（土）出し直し note「新人トリマーの一人立ちは、1頭まるごとではなく作業ごとに進める」
# 元：10/16 有料note「一人で最後まで終われる人の育て方」
# 見出し画像 00（2000x1047 @1.28 → 2560x1340）と図 01〜03（1280x800 @2 → 2560x1600）
import pathlib, asyncio
from playwright.async_api import async_playwright

HERE = pathlib.Path(__file__).parent
DOG = (HERE / '../../tools/salon_tiktok/schna/schna.svg').resolve().read_text()
DOG = DOG.replace("width='520' height='540'", "width='100%' height='100%'")

G1, G2, LG, Y, INK, SUB = '#24402f', '#3d6b4f', '#e8f2ec', '#f6d77a', '#1d2b22', '#4b5a50'
FONT = "'Noto Sans CJK JP','Noto Sans JP',sans-serif"
BASE = f"""<style>*{{margin:0;padding:0;box-sizing:border-box}}body{{font-family:{FONT};}}</style>"""

# 小物：5段の階段（一段ずつ進む）
STAIRS = f"""<svg viewBox='0 0 260 220' width='100%' height='100%'>
{''.join(f"<rect x='{10+i*48}' y='{170-i*36}' width='48' height='{40+i*36}' fill='{Y if i==4 else '#fff'}' stroke='{G1}' stroke-width='4'/><text x='{34+i*48}' y='{200}' text-anchor='middle' font-size='26' font-weight='900' fill='{G1}' font-family=\"{FONT}\">{i+1}</text>" for i in range(5))}
</svg>"""

# ---------- 見出し画像 ----------
header = f"""<html><head>{BASE}</head><body style='width:2000px;height:1047px;background:{G1};position:relative;overflow:hidden'>
<div style='position:absolute;left:1000px;top:30px;width:1800px;height:1800px;border-radius:50%;background:#2d5341'></div>
<div style='position:absolute;left:88px;top:88px;background:{Y};color:{INK};font-size:58px;font-weight:900;padding:16px 46px;border-radius:12px;letter-spacing:6px'>トリミングサロンの新人育成</div>
<div style='position:absolute;left:88px;top:250px;color:#fff;font-size:92px;font-weight:900;line-height:1.32'>新人トリマーの<br>一人立ちは、<br><span style='color:{Y};font-size:84px'>作業ごとに進める</span></div>
<div style='position:absolute;left:88px;top:760px;color:{Y};font-size:46px;font-weight:900;border-bottom:5px solid #5f9b74;padding-bottom:8px'>1頭まるごと任せる前に、できる作業から</div>
<div style='position:absolute;left:88px;top:900px;color:#fff;font-size:38px'>藤原とりみんぐ堂｜藤原直英</div>
<div style='position:absolute;left:1560px;top:70px;width:330px;height:280px'>{STAIRS}</div>
<div style='position:absolute;left:1290px;top:380px;width:640px;height:640px'>{DOG}</div>
</body></html>"""

# ---------- 図1：作業によって、今いる段階はちがう（例） ----------
STAGES = ['見る', '一緒にやる', '部分を一人で', '最後まで一人で', '一人で担当']
def row(name, lv):
    cells = ''.join(
        f"<div style='flex:1;height:70px;border-radius:10px;background:{(Y if i==lv-1 else G2) if i<lv else '#dbe6df'};margin-right:8px'></div>"
        for i in range(5))
    return f"""<div style='display:flex;align-items:center;margin-bottom:22px'>
<div style='width:190px;flex:none;font-size:36px;font-weight:900;color:{INK}'>{name}</div>
<div style='display:flex;flex:1'>{cells}</div>
<div style='width:250px;flex:none;margin-left:16px;font-size:30px;font-weight:900;color:{G1}'>{'①②③④⑤'[lv-1]} {STAGES[lv-1]}</div></div>"""
HL = ['見る', '一緒に<br>やる', '部分を<br>一人で', '最後まで<br>一人で', '一人で<br>担当']
heads = ''.join(f"<div style='flex:1;margin-right:8px;text-align:center;font-size:21px;font-weight:700;color:{SUB};line-height:1.3'>{'①②③④⑤'[i]}<br>{s}</div>" for i, s in enumerate(HL))
fig1 = f"""<html><head>{BASE}</head><body style='width:1280px;height:800px;background:{LG};padding:44px 50px'>
<div style='font-size:24px;color:{G2};font-weight:700'>図1</div>
<div style='font-size:46px;font-weight:900;color:{G1};margin:4px 0 26px'>同じ新人さんでも、作業によって今いる段階はちがう</div>
<div style='background:#fff;border-radius:20px;padding:30px 34px 14px'>
<div style='display:flex;margin:0 266px 0 190px;margin-bottom:18px'>{heads}</div>
{row('シャンプー', 4)}
{row('爪切り', 3)}
{row('耳掃除', 2)}
</div>
<div style='font-size:28px;font-weight:900;color:{INK};margin-top:26px'>全部の作業が④にそろったら、⑤「一人で担当」へ</div>
<div style='font-size:22px;color:{SUB};margin-top:10px'>作業と段階は（例）</div>
</body></html>"""

# ---------- 図2：任せ方の5段階と、次に進む目安 ----------
STEPS = [('見る', '先輩がやって見せる。新人さんは手順を声に出して説明', '道具・順番・保定の仕方を自分の言葉で言える'),
         ('一緒にやる', '作業を先輩と半分ずつ分けて担当', '3頭続けて、自分の担当に手直しが入らない'),
         ('部分を一人で', '1つの作業だけ一人で。先輩は手を出さずそばで見守る', 'その作業で5頭続けて手伝ってもらわない'),
         ('最後まで一人で', '1頭を通して一人で。お渡し前にだけ一緒に確認', '10頭、目標時間内で終わる'),
         ('一人で担当', '予約表に新人さんの名前。受付からお渡しまで一人で', 'お店で決めた基準がすべてできている')]
def st(i, t, d, ok):
    return f"""<div style='display:flex;align-items:stretch;margin-left:{i*34}px;margin-bottom:12px'>
<div style='width:310px;flex:none;white-space:nowrap;background:{Y if i==4 else G1};color:{INK if i==4 else '#fff'};border-radius:14px 0 0 14px;padding:14px 20px;display:flex;align-items:center;font-size:30px;font-weight:900'>{'①②③④⑤'[i]} {t}</div>
<div style='flex:1;background:#fff;border-radius:0 14px 14px 0;padding:10px 22px'>
<div style='font-size:22px;color:{SUB}'>{d}</div>
<div style='font-size:25px;font-weight:900;color:{G1};margin-top:3px'>{'一人で担当の目安' if i==4 else '次に進む目安'}：{ok}</div></div></div>"""
fig2 = f"""<html><head>{BASE}</head><body style='width:1280px;height:800px;background:{LG};padding:40px 50px'>
<div style='font-size:24px;color:{G2};font-weight:700'>図2</div>
<div style='font-size:44px;font-weight:900;color:{G1};margin:4px 0 22px'>任せ方は5段階。次に進む目安を先に決める</div>
{''.join(st(i, *s) for i, s in enumerate(STEPS))}
<div style='font-size:21px;color:{SUB};margin-top:8px'>3頭・5頭・10頭は目安。お店の犬種やメニューに合わせて決める</div>
</body></html>"""

# ---------- 図3：明日からの小さな一歩3つ ----------
def step(n, t, s):
    return f"""<div style='display:flex;align-items:center;gap:30px;background:#fff;border-radius:20px;padding:26px 34px;margin-bottom:24px'>
<div style='width:84px;height:84px;border-radius:50%;background:{G1};color:{Y};font-size:46px;font-weight:900;display:flex;align-items:center;justify-content:center;flex:none'>{n}</div>
<div><div style='font-size:35px;font-weight:900;color:{INK}'>{t}</div><div style='font-size:25px;color:{SUB};margin-top:6px'>{s}</div></div></div>"""
fig3 = f"""<html><head>{BASE}</head><body style='width:1280px;height:800px;background:{LG};padding:44px 50px'>
<div style='font-size:24px;color:{G2};font-weight:700'>図3</div>
<div style='font-size:46px;font-weight:900;color:{G1};margin:4px 0 32px'>明日からの小さな一歩3つ</div>
{step(1,'今、手伝ってもらっている作業を一緒に話す','爪切り・耳掃除・目のまわりなど、作業の名前で')}
{step(2,'1つだけ選んで、一人でやってもらう','先輩は手を出さずそばで見守る。「あと何頭で次へ」も伝える')}
{step(3,'始める前に、その子の作業の順番を決めてもらう','「この子はこの順番でやる」を新人さんが自分で決める')}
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
