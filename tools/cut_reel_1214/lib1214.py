# 12/11 カット中心リール「トイプードルのマッシュ マズル13mm」
# 元動画は LINE 経由の 720x1280。引きのばさず 720 のまま作る（文字は 1080 で描いて 720 に縮めて重ねる）
import subprocess, json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 720, 1280
S = 1.5  # 1080 で描いて 720 に縮める
BK = '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
BD = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
MD = '/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc'
def F(p, s): return ImageFont.truetype(p, int(s), index=0)
OUT = 'out'; os.makedirs(OUT, exist_ok=True)
V = {'a': 'src/a.mp4', 'b': 'src/b.mp4'}
CREAM = (243, 237, 227); BROWN = (35, 26, 23); YEL = (246, 215, 122); ORANGE = (240, 140, 40); RED = (214, 52, 52)
MMC = {'2mm': (239, 79, 134), '6mm': (75, 63, 240), '13mm': (243, 154, 30), '25mm': (41, 182, 246), 'ハサミ': (246, 200, 60)}

def run(c): subprocess.run(c, shell=True, check=True)

def text_w(d, t, f): return d.textbbox((0, 0), t, font=f)[2]

def overlay_label(title, sub, pill, card=None):
    """12/4 と同じ形：上のクリームの札（題＋小さい一言）、右下に3Dの白いカード＋その下に色の点とmm"""
    big = Image.new('RGBA', (int(W*S), int(H*S)), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    ft = F(BD, 46); fs = F(MD, 24)
    tw = text_w(d, title, ft); sw = text_w(d, sub, fs) if sub else 0
    bw = max(tw, sw) + 80; bh = 84 + (40 if sub else 0)
    x0 = (big.width - bw)//2; y0 = 252
    sh = Image.new('RGBA', big.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x0, y0+6, x0+bw, y0+bh+6), 24, fill=(0, 0, 0, 60))
    big = Image.alpha_composite(big, sh.filter(ImageFilter.GaussianBlur(10))); d = ImageDraw.Draw(big)
    d.rounded_rectangle((x0, y0, x0+bw, y0+bh), 24, fill=(244, 239, 231, 240))
    d.text(((big.width-tw)//2, y0+10), title, font=ft, fill=BROWN)
    if sub: d.text(((big.width-sw)//2, y0+80), sub, font=fs, fill=(110, 92, 80))
    if pill:
        col = MMC.get(pill.replace('✂ ', ''), MMC['ハサミ'])
        cx = 913  # カードとmm札のまん中（1080の座標）
        if card:
            cs = 276; cxl = cx - cs//2; cy = 1350
            sh = Image.new('RGBA', big.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((cxl, cy+6, cxl+cs, cy+cs+6), 26, fill=(0, 0, 0, 70))
            big = Image.alpha_composite(big, sh.filter(ImageFilter.GaussianBlur(10))); d = ImageDraw.Draw(big)
            d.rounded_rectangle((cxl, cy, cxl+cs, cy+cs), 26, fill=(255, 255, 255, 255))
            im = Image.open(card).convert('RGB').resize((cs-16, cs-16), Image.LANCZOS)
            m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width, im.height), 20, fill=255)
            big.paste(im, (cxl+8, cy+8), m)
            py = cy + cs + 22
        else:
            py = 1650
        fp = F(BD, 34); pw = text_w(d, pill, fp) + 92; ph = 66
        px = cx - pw//2
        d.rounded_rectangle((px, py, px+pw, py+ph), 33, fill=(255, 255, 255, 240))
        d.ellipse((px+22, py+20, px+48, py+46), fill=col)
        d.text((px+62, py+9), pill, font=fp, fill=BROWN)
    return big.resize((W, H), Image.LANCZOS)

def ribbon(d, cx, y, text, f):
    tw = text_w(d, text, f); w = tw + 110; h = 74; x = cx - w//2
    dark = (150, 28, 28)
    d.polygon([(x-34, y+14), (x+6, y+14), (x+6, y+h+10), (x-34, y+h+10), (x-16, y+12+(h-4)//2)], fill=dark)
    d.polygon([(x+w+34, y+14), (x+w-6, y+14), (x+w-6, y+h+10), (x+w+34, y+h+10), (x+w+16, y+12+(h-4)//2)], fill=dark)
    d.rectangle((x, y, x+w, y+h), fill=RED)
    d.text((x+55, y+7), text, font=f, fill=(255, 255, 255))

def overlay_title():
    big = Image.new('RGBA', (int(W*S), int(H*S)), (0, 0, 0, 0))
    sh = Image.new('RGBA', big.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    d = ImageDraw.Draw(big)
    ribbon(d, big.width//2, 70, '✂ 時短術', F(BK, 46))
    def line(y, parts, f):
        tot = sum(text_w(d, t, f) for t, _ in parts); x = (big.width - tot)//2
        for t, c in parts:
            ds.text((x+4, y+6), t, font=f, fill=(0, 0, 0, 150))
            x += text_w(d, t, f)
        x = (big.width - tot)//2
        return x
    rows = [(200, [('トイプードルの顔', (255, 255, 255))], F(BK, 44)),
            (270, [('ミリ数を', (255, 255, 255)), ('分けて', ORANGE)], F(BK, 112)),
            (405, [('マッシュ', ORANGE), ('に', (255, 255, 255))], F(BK, 112)),
            (550, [('ストップ周り2・頭25・マズル13・あご下6mm', (255, 255, 255))], F(BK, 40))]
    for y, parts, f in rows: line(y, parts, f)
    big = Image.alpha_composite(big, sh.filter(ImageFilter.GaussianBlur(6))); d = ImageDraw.Draw(big)
    for y, parts, f in rows:
        tot = sum(text_w(d, t, f) for t, _ in parts); x = (big.width - tot)//2
        for t, c in parts:
            d.text((x, y), t, font=f, fill=c); x += text_w(d, t, f)
    return big.resize((W, H), Image.LANCZOS)

def frame(src, t, path):
    run(f'ffmpeg -v error -y -ss {t} -i {V[src]} -frames:v 1 {path}')

def panel_end(imgs, labels, head, save, follow):
    """クリーム地に BEFORE/AFTER を並べる最後の画面"""
    big = Image.new('RGB', (int(W*S), int(H*S)), CREAM); d = ImageDraw.Draw(big)
    ribbon(d, big.width//2, 140, '✂ 時短術', F(BK, 36))
    fh = F(BK, 46); w = text_w(d, head, fh); d.text(((big.width-w)//2, 230), head, font=fh, fill=BROWN)
    n = len(imgs); gap = 22; cw = (big.width - 80 - gap*(n-1))//n; ch = int(cw*16/9) if n == 2 else int(cw*2.15)
    y0 = 360
    for i, (im, lb) in enumerate(zip(imgs, labels)):
        im = Image.open(im).convert('RGB')
        r = cw/ch; iw, ih = im.size
        if iw/ih > r: nw = int(ih*r); im = im.crop(((iw-nw)//2, 0, (iw-nw)//2+nw, ih))
        else: nh = int(iw/r); top = int((ih-nh)*0.35); im = im.crop((0, top, iw, top+nh))
        im = im.resize((cw, ch), Image.LANCZOS)
        mask = Image.new('L', (cw, ch), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, cw, ch), 18, fill=255)
        x = 40 + i*(cw+gap); big.paste(im, (x, y0), mask)
        fl = F(BK, 24); lw = text_w(d, lb, fl)+30
        col = BROWN if i < n-1 else ORANGE
        d.rounded_rectangle((x+(cw-lw)//2, y0-18, x+(cw+lw)//2, y0+20), 12, fill=col); d.text((x+(cw-lw)//2+15, y0-16), lb, font=fl, fill=(255, 255, 255))
    y = y0 + ch + 80
    fs = F(BD, 36); w = text_w(d, save, fs); d.text(((big.width-w)//2, y), save, font=fs, fill=BROWN)
    if follow:
        y += 90; fb = F(BD, 28); t1 = 'フォローで次の回も届きます'; t2 = '@naohide_fujiwara'
        bw = max(text_w(d, t1, fb), text_w(d, t2, fb)) + 120; bx = (big.width-bw)//2
        d.rounded_rectangle((bx, y, bx+bw, y+100), 18, fill=(255, 255, 255))
        d.rounded_rectangle((bx+18, y+22, bx+74, y+78), 14, fill=(214, 41, 118)); d.rounded_rectangle((bx+30, y+34, bx+62, y+66), 9, outline=(255, 255, 255), width=4); d.ellipse((bx+38, y+42, bx+54, y+58), outline=(255, 255, 255), width=4)
        d.text((bx+92, y+12), t1, font=fb, fill=BROWN); d.text((bx+92, y+52), t2, font=F(BK, 28), fill=(214, 41, 118))
    return big.resize((W, H), Image.LANCZOS)

def panel_compare(imgs, labels, head):
    big = Image.new('RGB', (int(W*S), int(H*S)), CREAM); d = ImageDraw.Draw(big)
    fh = F(BK, 50); w = text_w(d, head, fh); d.text(((big.width-w)//2, 250), head, font=fh, fill=BROWN)
    cw = (big.width-80-22)//2; ch = int(cw*1.6); y0 = 400
    for i, (im, lb) in enumerate(zip(imgs, labels)):
        im = Image.open(im).convert('RGB'); iw, ih = im.size; r = cw/ch
        nh = int(iw/r); top = int((ih-nh)*0.3); im = im.crop((0, top, iw, top+nh)).resize((cw, ch), Image.LANCZOS)
        mask = Image.new('L', (cw, ch), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, cw, ch), 18, fill=255)
        x = 40+i*(cw+22); big.paste(im, (x, y0), mask)
        fl = F(BK, 28); lw = text_w(d, lb, fl)+36
        d.rounded_rectangle((x+(cw-lw)//2, y0-22, x+(cw+lw)//2, y0+24), 14, fill=BROWN if i == 0 else ORANGE); d.text((x+(cw-lw)//2+18, y0-20), lb, font=fl, fill=(255, 255, 255))
    return big.resize((W, H), Image.LANCZOS)

def tts(text, path):
    run(f'python3 /home/claude/fm/tools/voicevox/tts.py "{text}" {path} 1.15 metan')
    return float(subprocess.check_output(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {path}', shell=True))

