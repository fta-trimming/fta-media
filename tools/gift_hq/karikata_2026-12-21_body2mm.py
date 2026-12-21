# 12/21 画質の見張り：刈り方シート「シュナウザーのボディライン」を、文字のまま（ベクター）のPDFに作り直す。
# 前の版（gift/2026-12-21/karikata_body2mm_v1.pdf）は文字も写真も1枚の絵・JPEG画質75相当で、文字のふちがにじんでいた。
# 文・配置・写真は同じ。写真（中のしるし・札も）は前の版のPDFから取り出した絵（pdfimages -j）を切りぬくので、細かさは前と同じ。
# 文字の位置と大きさは、前の版の絵から文字の範囲を測って合わせる。
# 使い方: python3 karikata_2026-12-21_body2mm.py <1ページ目の絵.jpg> <2ページ目の絵.jpg> <出力.pdf> [確かめ用PNGの頭]
import sys, io, base64
from html import escape
import numpy as np
from PIL import Image, ImageFont
from playwright.sync_api import sync_playwright
W, H = 2480, 3508
FP = '/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc'
WT = {'BK': ('Black', 900), 'BD': ('Bold', 700), 'MD': ('Medium', 500)}
CREAM, DARK, YEL, WHITE, RED, GRAY = '#f5ece3', '#231917', '#f6d77a', '#ffffff', '#d83331', '#7a6a60'
def F(w, s): return ImageFont.truetype(FP % WT[w][0], s, index=0)
pages = [np.asarray(Image.open(p).convert('RGB')).astype(int) for p in sys.argv[1:3]]
srcs = [Image.open(p).convert('RGB') for p in sys.argv[1:3]]
for s in srcs: assert s.size == (W, H)
MASK = {
    'yel': lambda a: (a[..., 0] > 215) & (a[..., 1] > 180) & (a[..., 2] < 170) & (a[..., 2] > 50),
    'white': lambda a: a.min(2) > 200,
    'dark': lambda a: a.max(2) < 100,
    'red': lambda a: (a[..., 0] > 170) & (a[..., 1] < 100) & (a[..., 2] < 100),
    'gray': lambda a: (a.max(2) - a.min(2) < 40) & (a.max(2) > 80) & (a.max(2) < 175),
}
COL = {'yel': YEL, 'white': WHITE, 'dark': DARK, 'red': RED, 'gray': GRAY}
def ink(pg, box, m):
    x0, y0, x1, y1 = box; mk = MASK[m](pages[pg][y0:y1, x0:x1])
    ys = np.where(mk.sum(1) >= 2)[0]; xs = np.where(mk.sum(0) >= 2)[0]
    return x0 + xs[0], y0 + ys[0], x0 + xs[-1] + 1, y0 + ys[-1] + 1
def T(pg, t, w, m, box, size=None):
    l, tp, r, b = ink(pg, box, m)
    if size is None:  # 前の版の文字の幅に合わせて大きさを決める
        lo, hi = 10, 300
        while hi - lo > 0.25:
            mid = (lo + hi) / 2; bb = F(w, round(mid)).getbbox(t)
            lo, hi = (mid, hi) if bb[2] - bb[0] < r - l else (lo, mid)
        size = round(lo)
    f = F(w, size); bb = f.getbbox(t); asc = f.getmetrics()[0]
    return f'<text x="{l-bb[0]}" y="{tp-bb[1]+asc}" font-size="{size}" font-weight="{WT[w][1]}" fill="{COL[m]}" xml:space="preserve">{escape(t)}</text>'
def R(x0, y0, x1, y1, r, c, stroke=''):
    return f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" rx="{r}" fill="{c}" {stroke}/>'
def photo(pg, x0, y0, x1, y1):
    b = io.BytesIO(); srcs[pg].crop((x0, y0, x1, y1)).save(b, 'JPEG', quality=95, subsampling=0)
    return f'<image x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" preserveAspectRatio="none" href="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}"/>'
def head(pg, n):
    s = R(0, 0, W, H, 0, CREAM) + R(0, 0, W, 331, 0, DARK)
    s += T(pg, 'シュナウザーのボディライン 刈り方シート', 'BK', 'yel', (0, 80, W, 215))
    s += T(pg, 'ボディ 2mm ／ バリカン', 'BD', 'white', (100, 215, 760, 300))
    s += T(pg, '藤原アタッチメント塾 @naohide_fujiwara', 'BD', 'white', (780, 215, 1860, 300))
    s += T(pg, n, 'BD', 'white', (1860, 215, 2010, 300))
    return s
CARD = 'stroke="%s" stroke-width="6"' % DARK
def card(pg, x0, x1, y1, title, lines=None, ph=True):
    s = R(x0 + 3, 423, x1 - 3, y1 - 3, 40, WHITE, CARD) + R(x0 + 30, 450, x1 - 29, 541, 30, DARK)
    s += T(pg, title, 'BK', 'yel', (x0 + 40, 458, x1 - 40, 538))
    if ph: s += photo(pg, x0 + 40, 570, x1 - 40, 2384)
    for i, t in enumerate(lines or []):
        y = 2415 + i * 78; s += T(pg, t, 'BD', 'dark', (x0 + 40, y, x1 - 40, y + 70))
    return s
p1 = head(0, '1/2')
p1 += card(0, 100, 1201, 2648, '① 体の横のライン', ['肘の2〜3cm上 → タックアップ', '→ 座骨端と飛節の真ん中', '斜めにつなぎ、この下は残す'])
p1 += card(0, 1280, 2381, 2648, '③ 後肢の内側', ['座骨端と飛節の半分から', '陰部に向かって刈る', '後ろから見て「W」になる'])
p1 += T(0, '※写真は頭が上・背中が右の向き（横から見たところ）です', 'MD', 'gray', (100, 3320, 2400, 3410))
p2 = head(1, '2/2')
p2 += card(1, 100, 1201, 2648, '④ 前胸', ['胸骨端まで刈る', '胸骨端から白い部分を残して', '肘へつなげる'])
p2 += card(1, 1280, 2381, 1921, '刃の長さ（ミリ数）', ph=False)
for (y0, y1), lab, val in zip([(600, 750), (780, 930), (960, 1110), (1140, 1290)], ['ボディ', '尾（表）', '尾（裏）', '肛門まわり'], ['2mm', '2mm', '1mm', '1mm']):
    p2 += R(1330, y0, 2332, y1, 24, CREAM) + T(1, lab, 'BK', 'dark', (1345, y0 + 10, 2000, y1 - 10)) + T(1, val, 'BK', 'red', (2000, y0 + 10, 2325, y1 - 10))
p2 += T(1, '尾の表はボディと同じミリ数。', 'BD', 'dark', (1320, 1340, 2340, 1415)) + T(1, '裏と肛門まわりは衛生的に短めに。', 'BD', 'dark', (1320, 1418, 2340, 1495))
p2 += R(1280, 1980, 2381, 3331, 40, DARK)
p2 += T(1, '刈る順番', 'BK', 'yel', (1300, 2035, 2360, 2135))
for t, (y0, y1) in zip(['① 体の横のライン', '② 尾', '③ 後肢の内側（W）', '④ 前胸 → 肘へ'], [(2175, 2270), (2325, 2420), (2475, 2570), (2625, 2720)]):
    p2 += T(1, t, 'BK', 'white', (1300, y0, 2360, y1))
p2 += T(1, '次は、カットに続く ▶', 'BK', 'yel', (1300, 2990, 2360, 3095))
p2 += T(1, '保存して、次のカットで見返してね', 'MD', 'white', (1300, 3120, 2360, 3200))
html = '<meta charset="utf-8"><title>シュナウザーのボディライン 刈り方シート</title><style>@page{size:210mm 297mm;margin:0}html,body{margin:0;background:#f5ece3}svg{display:block;width:210mm;height:296.9mm;page-break-after:always;font-family:"Noto Sans CJK JP"}svg:last-child{page-break-after:auto}</style>' + ''.join(f'<svg viewBox="0 0 {W} {H}" preserveAspectRatio="none" lang="ja">{p}</svg>' for p in (p1, p2))
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); pg.set_content(html); pg.wait_for_timeout(800)
    pg.pdf(path=sys.argv[3], prefer_css_page_size=True, print_background=True)
    if len(sys.argv) > 4:  # 確かめ用：同じ大きさのPNG
        for i, p in enumerate((p1, p2)):
            pg.set_viewport_size({'width': W, 'height': H})
            pg.set_content(f'<meta charset="utf-8"><style>html,body{{margin:0}}svg{{display:block;font-family:"Noto Sans CJK JP"}}</style><svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" lang="ja">{p}</svg>')
            pg.wait_for_timeout(500); pg.screenshot(path=f'{sys.argv[4]}{i}.png')
    b.close()
