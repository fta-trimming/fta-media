# 12/5（土）出し直し note「トリミングサロンのリピートは、「また伸びたら来ますね」の常連さんから増やす」
# 見出し画像 00（2000x1047 @1.28 → 2560x1340）と図 01〜03（1280x800 @2 → 2560x1600）
import pathlib, asyncio
from playwright.async_api import async_playwright

HERE = pathlib.Path(__file__).parent
DOG = (HERE / '../../tools/salon_tiktok/schna/schna.svg').resolve().read_text()
DOG = DOG.replace("width='520' height='540'", "width='100%' height='100%'")

G1, G2, LG, Y, CR, INK = '#24402f', '#3d6b4f', '#e8f2ec', '#f6d77a', '#f3ede3', '#1d2b22'
FONT = "'Noto Sans CJK JP','Noto Sans JP',sans-serif"
BASE = f"""<style>*{{margin:0;padding:0;box-sizing:border-box}}body{{font-family:{FONT};}}</style>"""

def months(on, color, now=True):
    cells = ''
    for m in range(1, 13):
        fill = color if m in on else 'transparent'
        stroke = color if m in on else '#b9c7be'
        cells += f"<div style='width:34px;height:34px;border-radius:50%;background:{fill};border:3px solid {stroke}'></div>"
    return f"<div style='display:flex;gap:9px'>{cells}</div>"

def marks(n, color):
    return ''.join(f"<div style='width:30px;height:30px;border-radius:50%;background:{color};display:inline-block;margin-right:8px'></div>" for _ in range(n))

# ---------- 見出し画像 ----------
cal = ''
pattern = [1,2,5,6,10]
for m in range(1,13):
    on = m in pattern
    cal += f"<div style='width:58px;height:58px;border-radius:12px;background:{'#fff' if not on else Y};display:flex;align-items:center;justify-content:center;font-size:22px;font-weight:700;color:{INK}'>{m}月</div>"
header = f"""<html><head>{BASE}</head><body style='width:2000px;height:1047px;background:{G1};position:relative;overflow:hidden'>
<div style='position:absolute;left:1000px;top:30px;width:1800px;height:1800px;border-radius:50%;background:#2d5341'></div>
<div style='position:absolute;left:88px;top:88px;background:{Y};color:{INK};font-size:58px;font-weight:900;padding:16px 46px;border-radius:12px;letter-spacing:6px'>トリミングサロンのリピート</div>
<div style='position:absolute;left:88px;top:250px;color:#fff;font-size:92px;font-weight:900;line-height:1.32'>リピートは、<br><span style='font-size:78px'>「また伸びたら来ますね」の</span><br><span style='color:{Y}'>常連さんから増やす</span></div>
<div style='position:absolute;left:88px;top:742px;color:{Y};font-size:46px;font-weight:900;border-bottom:5px solid #5f9b74;padding-bottom:8px'>先に伝えるのは、間隔がばらばらな子</div>
<div style='position:absolute;left:88px;top:900px;color:#fff;font-size:38px'>藤原とりみんぐ堂｜藤原直英</div>
<div style='position:absolute;left:1230px;top:70px;width:690px;background:rgba(255,255,255,.12);border-radius:24px;padding:22px'>
  <div style='color:#fff;font-size:28px;font-weight:700;margin-bottom:14px'>来てくれた月（例）</div>
  <div style='display:grid;grid-template-columns:repeat(6,58px);gap:14px 44px'>{cal}</div>
</div>
<div style='position:absolute;left:1300px;top:400px;width:640px;height:620px'>{DOG}</div>
</body></html>"""

# ---------- 図1 ----------
def row(title, sub, on, color, n, hl=False):
    bd = f'6px solid {Y}' if hl else '3px solid #d5e2da'
    tag = f"<div style='position:absolute;left:400px;top:-24px;background:{Y};color:{INK};font-weight:900;font-size:26px;padding:6px 20px;border-radius:10px'>「また伸びたら来ますね」の子</div>" if hl else ''
    return f"""<div style='position:relative;background:#fff;border:{bd};border-radius:20px;padding:14px 30px;display:flex;align-items:center;gap:24px;margin-bottom:22px'>{tag}
<div style='width:350px'><div style='font-size:30px;font-weight:900;color:{INK}'>{title}</div><div style='font-size:24px;color:#4b5a50;margin-top:6px'>{sub}</div></div>
<div>{months(on,color)}</div>
<div style='margin-left:auto;text-align:right'><div style='font-size:22px;color:#4b5a50'>10頭のうち</div><div style='font-size:54px;font-weight:900;color:{INK}'>{n}<span style='font-size:28px'>頭</span></div></div></div>"""

lbl = ''.join(f"<div style='width:34px;text-align:center;font-size:18px;color:#4b5a50'>{m}</div>" for m in range(1,13))
fig1 = f"""<html><head>{BASE}</head><body style='width:1280px;height:800px;background:{LG};padding:44px 50px'>
<div style='font-size:24px;color:{G2};font-weight:700'>図1</div>
<div style='font-size:46px;font-weight:900;color:{G1};margin:4px 0 22px'>常連さんを、来る間隔で見ると3つに分かれる</div>
<div style='display:flex;gap:30px;padding-left:404px;margin-bottom:8px'><div style='display:flex;gap:9px'>{lbl}</div><div style='font-size:18px;color:#4b5a50;margin-left:10px'>（月）</div></div>
{row('決まった間隔で来る子','例：2か月ごと',[1,3,5,7,9,11],G2,4)}
{row('間隔がばらばらな子','例：1か月〜4か月',[1,2,5,6,10],'#d9b23a',4,True)}
{row('3か月以上あいている子','例：最後の来店から5か月',[1,3,5,7],'#9aa59e',2)}
<div style='font-size:22px;color:#4b5a50;margin-top:4px'>●＝来てくれた月。来た月・頭数はすべて（例）</div>
</body></html>"""

# ---------- 図2 ----------
def card(title, say, ex, color, hl=False):
    bd = f'6px solid {Y}' if hl else '3px solid #d5e2da'
    top = f"<div style='background:{Y};color:{INK};font-weight:900;font-size:26px;padding:6px 18px;border-radius:10px;display:inline-block;margin-bottom:14px'>いちばん先に</div>" if hl else "<div style='height:52px'></div>"
    return f"""<div style='flex:1;background:#fff;border:{bd};border-radius:20px;padding:26px 26px'>{top}
<div style='display:flex;align-items:center;gap:12px'><div style='width:26px;height:26px;border-radius:50%;background:{color}'></div><div style='font-size:25px;font-weight:900;color:{INK};white-space:nowrap'>{title}</div></div>
<div style='font-size:24px;color:#4b5a50;margin:22px 0 8px'>伝えること</div>
<div style='font-size:34px;font-weight:900;color:{G1};line-height:1.4;min-height:150px'>{say}</div>
<div style='background:{LG};border-radius:14px;padding:16px 18px;font-size:23px;color:{INK};line-height:1.5;min-height:110px'>{ex}</div></div>"""

fig2 = f"""<html><head>{BASE}</head><body style='width:1280px;height:800px;background:{LG};padding:44px 50px'>
<div style='font-size:24px;color:{G2};font-weight:700'>図2</div>
<div style='font-size:46px;font-weight:900;color:{G1};margin:4px 0 34px'>お迎えで伝えることを、3つで分ける</div>
<div style='display:flex;gap:26px'>
{card('決まった間隔で来る子','今日よかった<br>ところ','「今日も最後まで、おりこうでしたよ」',G2)}
{card('間隔がばらばらな子','次に見るところ<br>＋理由＋時期','「わきが絡まりやすいので、4週間後くらいに、また見せてください」','#d9b23a',True)}
{card('3か月以上あいている子','来てくれた<br>うれしさから','「会えてうれしいです。元気にしていましたか？」','#9aa59e')}
</div>
<div style='font-size:22px;color:#4b5a50;margin-top:22px'>言葉は（例）。お店のいつもの言い方でかまいません</div>
</body></html>"""

# ---------- 図3 ----------
def step(n, t, s):
    return f"""<div style='display:flex;align-items:center;gap:30px;background:#fff;border-radius:20px;padding:26px 34px;margin-bottom:24px'>
<div style='width:84px;height:84px;border-radius:50%;background:{G1};color:{Y};font-size:46px;font-weight:900;display:flex;align-items:center;justify-content:center;flex:none'>{n}</div>
<div><div style='font-size:36px;font-weight:900;color:{INK}'>{t}</div><div style='font-size:25px;color:#4b5a50;margin-top:6px'>{s}</div></div></div>"""

fig3 = f"""<html><head>{BASE}</head><body style='width:1280px;height:800px;background:{LG};padding:44px 50px'>
<div style='font-size:24px;color:{G2};font-weight:700'>図3</div>
<div style='font-size:46px;font-weight:900;color:{G1};margin:4px 0 32px'>明日からの小さな一歩3つ</div>
{step(1,'明日の予約から「間隔がばらばらな子」に印','カルテで、前の2〜3回の来店日を見るだけ')}
{step(2,'その子のカルテに、伝える一言を1行','次に見るところ・理由・時期の3つ')}
{step(3,'お迎えで、その1行をそのまま伝える','スタッフも同じ1行を見れば、同じことが言える')}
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
