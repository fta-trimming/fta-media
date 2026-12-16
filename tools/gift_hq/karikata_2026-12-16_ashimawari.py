# 12/16 画質の見張り：刈り方シート「チワワの足回り」を、文字のまま（ベクター）のPDFに作り直す。
# 前の版（tools/cut_reel_1216/gift.py）は文字も写真も1枚の絵・JPEG画質75相当だった。文・配置・写真は同じ。
# 写真は前の版のPDFから取り出した絵（pdfimages -all）を切りぬく（元の動画が届いたら out/g_*.png から作り直せる）。
# 使い方: python3 karikata_2026-12-16_ashimawari.py <2ページ目の絵.jpg> <出力.pdf>
import sys, io, base64
from html import escape
from PIL import Image, ImageFont
from playwright.sync_api import sync_playwright
W, H = 2480, 3508
FP = '/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc'
WT = {'BK': ('Black', 900), 'BD': ('Bold', 700), 'MD': ('Medium', 500)}
CREAM, BROWN, YEL, WHITE, GRAY = '#f3ede3', '#231a17', '#f6d77a', '#fff', '#6e5c50'
def F(w, s): return ImageFont.truetype(FP % WT[w][0], s, index=0)
def tw(t, w, s): return F(w, s).getbbox(t)[2]
def T(x, y, t, w, s, c): return f'<text x="{x}" y="{y+F(w, s).getmetrics()[0]}" font-size="{s}" font-weight="{WT[w][1]}" fill="{c}" xml:space="preserve">{escape(t)}</text>'
def R(x0, y0, x1, y1, r, c): return f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="{r}" fill="{c}"/>'
def head(sub): return R(0, 0, W, H, 0, CREAM) + R(0, 0, W, 360, 0, BROWN) + T(140, 70, 'チワワの足回り', 'BK', 116, WHITE) + T(140, 230, sub, 'BD', 58, YEL)
def foot(n): return T(140, H-150, '藤原直英｜アタッチメントで９０％作るカット  @naohide_fujiwara   '+n, 'MD', 44, '#78645a')
p1 = head('刈り方シート ①バリカン主体 と ハサミだけ のちがい')
for x0, x1, cx, t, b, c in ((900, 1430, 1165, 'バリカン主体', YEL, BROWN), (1530, 2360, 1945, 'ハサミだけ', BROWN, WHITE)):
    p1 += R(x0, 430, x1, 540, 40, b) + T(cx-tw(t, 'BK', 60)//2, 445, t, 'BK', 60, c)
y = 600; rh = 520
for no, pl, lt, lm, rt, rm in [('①', '足裏', 'ミニバリカン', '肉球からはみ出た毛', 'ハサミ', '肉球からはみ出た毛'),
                               ('②', '足のフチ', 'ミニバリカン', 'フチを刈るだけ', 'ハサミ', '丸く切り回す'),
                               ('③', '甲', '3mmのバリカン', '刃の長さで、そろう', 'セニング', '段差をなじませる')]:
    p1 += R(120, y, W-120, y+rh-40, 40, WHITE) + T(170, y+150, no, 'BK', 110, BROWN) + T(330, y+165, pl, 'BK', 88, BROWN)
    s = 72
    while tw(lt, 'BK', s) > 500: s -= 1   # 「3mmのバリカン」が枠からはみ出ていたので、枠に入る大きさに
    p1 += R(880, y+40, 1450, y+rh-80, 30, '#fcf4d6') + T(920, y+110+(72-s), lt, 'BK', s, BROWN) + T(920, y+240, lm, 'MD', 50, GRAY)
    p1 += R(1510, y+40, W-160, y+rh-80, 30, '#f0e9de') + T(1550, y+110, rt, 'BK', 72, BROWN) + T(1550, y+240, rm, 'MD', 50, GRAY)
    y += rh
p1 += R(120, y+20, W-120, y+560, 50, BROWN) + R(180, y+70, 480, y+150, 30, '#d63434')
p1 += T(330-tw('POINT', 'BK', 60)//2, y+65, 'POINT', 'BK', 60, WHITE)
p1 += T(180, y+190, 'ハサミが苦手なら、バリカン主体でOK', 'BK', 84, YEL) + T(180, y+320, '長さは3mmの刃が決めてくれるので、', 'BD', 58, WHITE) + T(180, y+410, '再現性（だれがやっても同じ仕上がり）が高い。', 'BD', 58, WHITE) + foot('1/2')
src = Image.open(sys.argv[1]).convert('RGB'); assert src.size == (W, H)
p2 = head('刈り方シート ②写真で見る（足裏・仕上がり）'); k = 0
def photo(x, y, cw, ch, lab, col, tc):
    global p2, k
    b = io.BytesIO(); src.crop((x, y, x+cw, y+ch)).save(b, 'JPEG', quality=95, subsampling=0); k += 1
    w = tw(lab, 'BK', 56)+70; x0 = x+(cw-w)//2
    p2 += f'<clipPath id="c{k}"><rect x="{x+1}" y="{y+1}" width="{cw-2}" height="{ch-2}" rx="41"/></clipPath><image x="{x}" y="{y}" width="{cw}" height="{ch}" clip-path="url(#c{k})" href="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}"/>'
    p2 += R(x0-4, y-52, x0+w+4, y+46, 32, col) + T(x0+35, y-45, lab, 'BK', 56, tc)
cw = (W-240-80)//2; ch = cw; ch2 = int(cw*1.1); y0 = 520+ch+140
photo(120, 520, cw, ch, '足裏：ミニバリカン', YEL, BROWN); photo(200+cw, 520, cw, ch, '足裏：ハサミ', BROWN, WHITE)
photo(120, y0, cw, ch2, '仕上がり：バリカン主体', YEL, BROWN); photo(200+cw, y0, cw, ch2, '仕上がり：ハサミだけ', BROWN, WHITE)
y = y0+ch2+60
p2 += T(140, y, '仕上がりは、ほとんど同じ。', 'BK', 80, BROWN) + T(140, y+120, 'ハサミに自信がないうちは、バリカン主体で、', 'BD', 56, GRAY) + T(140, y+200, 'まず「同じ仕上がり」を安定して出せるようにする。', 'BD', 56, GRAY) + foot('2/2')
html = '<meta charset="utf-8"><title>チワワの足回り 刈り方シート</title><style>@page{size:210mm 297mm;margin:0}html,body{margin:0;background:#f3ede3}svg{display:block;width:210mm;height:296.9mm;page-break-after:always;font-family:"Noto Sans CJK JP"}svg:last-child{page-break-after:auto}</style>' + ''.join(f'<svg viewBox="0 0 {W} {H}" preserveAspectRatio="none" lang="ja">{p}</svg>' for p in (p1, p2))
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_content(html); pg.wait_for_timeout(500)
    pg.pdf(path=sys.argv[2], prefer_css_page_size=True, print_background=True); b.close()
