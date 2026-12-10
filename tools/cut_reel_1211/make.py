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
V = {'v1': 'v1.mp4', 'v2': 'v2.mp4', 'v3': 'v3.mp4'}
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

# 場面： (種類, 元, 開始, 速さ, 上限, 最短秒, 題, 一言, 右下, 声)
C3 = 'r3d/card_{}.png'
# 場面： (種類, [(元, 開始, 終わり)...], 速さ, 題, 一言, 右下, 3D, 声)
SC = [
 ('title', [('v2', 97.0, 100.6)], 1.0, '', '', '', None, 'トイプードルの顔。ミリ数を分けて、マッシュに。'),
 ('still', [], 1.0, 'BEFORE', 'ここから、場所ごとにミリ数を分けて刈ります', '', None, '場所ごとに、ミリ数を分けて刈ります。'),
 ('clip', [('v1', 4.5, 13.5)], 2.0, '① ストップ周り 2mm', '目頭のあたりをすっきり', '2mm', 'eye', 'まず、ストップ周りは、2ミリ。'),
 ('clip', [('v1', 37.2, 44.6)], 2.0, '② リップ 2mm', '口のまわりを短く', '2mm', 'lip', 'リップも、2ミリ。'),
 ('clip', [('v1', 51.5, 62.0)], 2.0, '③ 頭頂部 25mm', 'マッシュの、大きめの頂点', '25mm', 'top', '頭のてっぺんは、25ミリ。マッシュの、大きめの頂点に。'),
 ('clip', [('v1', 81.5, 91.7)], 2.0, '④ フェイクイヤーの境 13mm', '首との境目を、上から下へ', '13mm', 'neck', 'フェイクイヤーのさかいは、13ミリ。'),
 ('clip', [('v1', 110.6, 118.8)], 2.0, '⑤ あご下 6mm', 'マッシュのあご下', '6mm', 'chin', 'あごしたは、6ミリ。'),
 ('clip', [('v3', 18.5, 30.0)], 2.0, '⑥ マズル・あご下サイド 13mm', '輪郭を作る', '13mm', 'mzside', 'マズルと、あごしたのサイドは、13ミリ。'),
 ('clip', [('v3', 66.5, 75.6)], 2.0, '⑦ マズルサイド 13mm', '横から見た丸み', '13mm', 'mzside2', 'マズルのサイドも、13ミリ。'),
 ('clip', [('v3', 89.3, 96.0)], 2.0, '⑧ 目の上 6mm', '目にかからない長さに', '6mm', 'brow', '目の上は、6ミリ。'),
 ('compare', [], 1.0, '', '', '', None, 'アタッチメント、かけ終わりました。'),
 ('clip', [('v2', 13.6, 23.0)], 1.25, '⑨ ハサミ：目にかかる毛', 'シザーリング', '✂ ハサミ', None, 'ここからハサミ。まず、目にかかる毛をカット。'),
 ('clip', [('v2', 26.3, 36.0)], 1.25, '⑩ ハサミ：マズル', 'パックリ割れるので、真ん中から分けてコーミング', '✂ ハサミ', None, 'マズルは、ぱっくり割れるので、真ん中から分けて、コーミング。'),
 ('clip', [('v2', 39.6, 52.0)], 1.25, '⑪ ハサミ：あご下から切り上げ', '幅は、目じりが目安', '✂ ハサミ', None, 'あごしたから切り上げて、幅は、目じりを目安に。'),
 ('clip', [('v2', 80.8, 92.1)], 1.0, '⑫ ハサミ：バランスを調整', '最後に全体を見て', '✂ ハサミ', None, '最後に、全体を見て、バランスを、調整します。'),
 ('end', [], 1.0, '', '', '', None, '保存して、次のカットで見返してね。'),
]
BLACK = {'v1': [(0, 3), (34, 37), (44.7, 47.7), (77.4, 80.4), (106.733, 109.733)], 'v2': [(4.7, 7.7), (10.3, 13.3), (23.1, 26.1), (36.3333, 39.3333), (77.6, 80.6), (92.2333, 95.2333), (113.4, 115.4)], 'v3': [(11.3, 14.3), (62.7, 65.7), (86.1, 89.1)]}
def no_black(src, a, b):
    for x, y in BLACK[src]:
        if a < y + 0.1 and b > x - 0.1: raise SystemExit(f'黒い札にかかる {src} {a}-{b}')

def build(final_kind):
    segs = []
    os.makedirs(f'{OUT}/f', exist_ok=True)
    frame('v1', 4.2, f'{OUT}/f/before.png')
    frame('v2', 8.6, f'{OUT}/f/attach.png')
    frame('v2', 104.0, f'{OUT}/f/after.png')
    for i, (k, rngs, sp, ti, sub, pill, c3, vo) in enumerate(SC):
        seg = f'{OUT}/s{i:02d}_{final_kind}.mkv'
        if os.environ.get('REDO') and str(i) not in os.environ['REDO'].split(',') and os.path.exists(seg):
            segs.append((seg, float(subprocess.check_output(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {seg}', shell=True)))); continue
        wav = f'{OUT}/vo{i:02d}.wav'; dv = tts(vo, wav)
        if k in ('clip', 'title'):
            for src, a, b in rngs: no_black(src, a, b)
            src, a, b = rngs[0]
            dur = (b - a)/sp
            if dur < dv + 0.4: raise SystemExit(f'声が長い {i} {dur} {dv}')
            ov = overlay_title() if k == 'title' else overlay_label(ti, sub, pill, C3.format(c3) if c3 else None)
            ov.save(f'{OUT}/ov{i:02d}.png')
            vf = f'[0:v]trim=start={a}:end={b},setpts=(PTS-STARTPTS)/{sp},fps=30,scale={W}:{H}[v];[v][1:v]overlay=0:0,format=yuv444p[o]'
            run(f'ffmpeg -v error -y -i {V[src]} -i {OUT}/ov{i:02d}.png -i {wav} -filter_complex "{vf};[2:a]apad,atrim=0:{dur}[a]" -map "[o]" -map "[a]" -t {dur} -c:v libx264 -qp 0 -preset ultrafast -c:a pcm_s16le -ar 48000 {seg}')
        else:
            dur = max({'still': 2.4, 'compare': 3.0, 'end': 6.0}[k], dv + 0.5)
            if k == 'still':
                base = Image.open(f'{OUT}/f/before.png').convert('RGBA')
                img = Image.alpha_composite(base, overlay_label(ti, sub, pill)).convert('RGB')
            elif k == 'compare':
                img = panel_compare([f'{OUT}/f/before.png', f'{OUT}/f/attach.png'], ['刈る前', 'アタッチメントの後'], 'アタッチメント、かけ終わり')
            else:
                img = panel_end([f'{OUT}/f/before.png', f'{OUT}/f/attach.png', f'{OUT}/f/after.png'], ['刈る前', 'アタッチメント後', '仕上げ'],
                                'ミリ数を分けて、マッシュのトイプードル', '保存して、次のカットで見返してね', final_kind == 'ig')
            img.save(f'{OUT}/st{i:02d}_{final_kind}.png')
            run(f'ffmpeg -v error -y -loop 1 -framerate 30 -i {OUT}/st{i:02d}_{final_kind}.png -i {wav} -filter_complex "[1:a]apad,atrim=0:{dur}[a]" -map 0:v -map "[a]" -t {dur} -vf format=yuv444p -c:v libx264 -qp 0 -preset ultrafast -c:a pcm_s16le -ar 48000 {seg}')
        segs.append((seg, dur))
    with open(f'{OUT}/list_{final_kind}.txt', 'w') as f:
        for s, _ in segs: f.write(f"file '{os.path.abspath(s)}'\n")
    out = f'{OUT}/reel_{final_kind}.mp4'
    run(f'ffmpeg -v error -y -f concat -safe 0 -i {OUT}/list_{final_kind}.txt -c:v libx264 -crf 14 -preset slow -profile:v high -tune film -x264-params keyint=60 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart {out}')
    tot = sum(d for _, d in segs)
    print(final_kind, round(tot, 1), 's')
    return segs

if __name__ == '__main__':
    kinds = sys.argv[1:] or ['ig']
    for k in kinds: build(k)
