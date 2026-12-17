# 12/17 画質の見張り：刈り方シート「ポメラニアンのアンダーライン」v3 を、文字のまま（ベクター）のPDFに作り直す。
# 前の版（tools/cut_reel_1218/gift.py）は文字も写真も1枚の絵・JPEG画質75相当だった。文・配置・写真は同じ。
# 写真（中のしるし・小さい字も）は前の版のPDFから取り出した絵（pdfimages -all）を切りぬくので、細かさは前と同じ。
# 使い方: python3 karikata_2026-12-18_underline.py <2ページ目の絵.jpg> <出力.pdf>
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
def head(sub): return R(0, 0, W, H, 0, CREAM) + R(0, 0, W, 360, 0, BROWN) + T(140, 70, 'ポメラニアンのアンダーライン', 'BK', 116, WHITE) + T(140, 230, sub, 'BD', 58, YEL)
def foot(n): return T(140, H-150, '藤原直英｜アタッチメントで９０％作るカット  @naohide_fujiwara   '+n, 'MD', 44, '#78645a')
p1 = head('刈り方シート ①切る順番とポイント（ハサミ）')
rows = [('①', '後ろ', '上側を整える', '座骨端（ざこったん＝お尻の骨の出っぱり）より上', '外側はゆるやかなアーチ'),
        ('②', '後ろ', '内側を丸く', '毛を手前にかき出し、真ん中から飛節へ', '反対側も同じように'),
        ('③', '横', 'アンダーライン', '目線を下げ、アンダーが見える位置で切る', '後肢から前胸へ1本のライン'),
        ('④', '前肢', 'およそ45度', '足を持ち、足先から肘へ広がるように', '後肢と太さをそろえる'),
        ('⑤', '前胸', '境を決める', '耳から前肢を結んだところを境にする', '反対側も同じ位置から'),
        ('⑥', '前胸', 'いちばん高く', '胸の骨のいちばん前をいちばん高くする', 'アンダーまでつなげる')]
y = 430; rh = 470
for no, pl, what, how, pt in rows:
    p1 += R(120, y, W-120, y+rh-40, 40, WHITE) + f'<circle cx="240" cy="{y+140}" r="80" fill="{YEL}"/>' + T(240-tw(no, 'BK', 100)//2, y+70, no, 'BK', 100, BROWN)
    p1 += T(170, y+245, pl, 'BK', 64, BROWN) + T(400, y+50, what, 'BK', 80, BROWN) + T(400, y+165, how, 'MD', 50, GRAY)
    p1 += R(400, y+255, 400+tw('POINT  '+pt, 'BD', 52)+60, y+345, 30, '#fcf4d6') + T(430, y+265, 'POINT  '+pt, 'BD', 52, BROWN)
    y += rh
p1 += foot('1/2')
src = Image.open(sys.argv[1]).convert('RGB'); assert src.size == (W, H)
p2 = head('刈り方シート ②写真で見る'); k = 0
def photo(x, y, cw, ch, lab, col, tc):
    global p2, k
    b = io.BytesIO(); src.crop((x, y, x+cw, y+ch)).save(b, 'JPEG', quality=95, subsampling=0); k += 1
    w = tw(lab, 'BK', 56)+70; x0 = x+(cw-w)//2
    p2 += f'<clipPath id="c{k}"><rect x="{x+1}" y="{y+1}" width="{cw-2}" height="{ch-2}" rx="41"/></clipPath><image x="{x}" y="{y}" width="{cw}" height="{ch}" clip-path="url(#c{k})" href="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}"/>'
    p2 += R(x0-4, y-52, x0+w+4, y+46, 32, col) + T(x0+35, y-45, lab, 'BK', 56, tc)
cw = (W-240-80)//2; ch = int(cw*1.45); ch2 = int(cw*0.8); y0 = 520+ch+150
photo(120, 520, cw, ch, '後ろ：アーチ', YEL, BROWN); photo(200+cw, 520, cw, ch, '横：1本のライン', YEL, BROWN)
photo(120, y0, cw, ch2, 'カット前', BROWN, WHITE); photo(200+cw, y0, cw, ch2, '仕上がり', YEL, BROWN)
p2 += T(140, y0+ch2+70, '後肢 → お腹 → 前胸を、1本につなぐ。', 'BK', 72, BROWN) + foot('2/2')
html = '<meta charset="utf-8"><title>ポメラニアンのアンダーライン 刈り方シート</title><style>@page{size:210mm 297mm;margin:0}html,body{margin:0;background:#f3ede3}svg{display:block;width:210mm;height:296.9mm;page-break-after:always;font-family:"Noto Sans CJK JP"}svg:last-child{page-break-after:auto}</style>' + ''.join(f'<svg viewBox="0 0 {W} {H}" preserveAspectRatio="none" lang="ja">{p}</svg>' for p in (p1, p2))
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_content(html); pg.wait_for_timeout(500)
    pg.pdf(path=sys.argv[2], prefer_css_page_size=True, print_background=True); b.close()
