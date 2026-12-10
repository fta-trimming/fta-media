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
MMC = {'2mm': (239, 79, 134), '6mm': (75, 63, 240), '13mm': (243, 154, 30), '25mm': (143, 95, 224), 'ハサミ': (246, 200, 60)}

def run(c): subprocess.run(c, shell=True, check=True)

def text_w(d, t, f): return d.textbbox((0, 0), t, font=f)[2]

def overlay_label(title, sub, pill):
    """上の帯にクリームの札（題＋小さい一言）、右下に白い丸札（色の点＋mm）"""
    big = Image.new('RGBA', (int(W*S), int(H*S)), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    ft = F(BK, 40); fs = F(MD, 22)
    tw = text_w(d, title, ft); sw = text_w(d, sub, fs) if sub else 0
    bw = max(tw, sw) + 64; bh = 74 + (34 if sub else 0)
    x0 = (big.width - bw)//2; y0 = 150
    sh = Image.new('RGBA', big.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x0, y0+6, x0+bw, y0+bh+6), 22, fill=(0, 0, 0, 70))
    big = Image.alpha_composite(big, sh.filter(ImageFilter.GaussianBlur(8))); d = ImageDraw.Draw(big)
    d.rounded_rectangle((x0, y0, x0+bw, y0+bh), 22, fill=CREAM+(245,))
    d.text(((big.width-tw)//2, y0+12), title, font=ft, fill=BROWN)
    if sub: d.text(((big.width-sw)//2, y0+70), sub, font=fs, fill=(110, 92, 80))
    if pill:
        fp = F(BK, 30); pw = text_w(d, pill, fp) + 74; ph = 56
        px = big.width - pw - 40; py = int(H*S) - 360
        d.rounded_rectangle((px, py, px+pw, py+ph), 28, fill=(255, 255, 255, 240))
        col = MMC.get(pill.replace('✂ ', ''), MMC['ハサミ'])
        d.ellipse((px+18, py+18, px+38, py+38), fill=col)
        d.text((px+50, py+8), pill, font=fp, fill=BROWN)
    return big.resize((W, H), Image.LANCZOS)

def overlay_title():
    big = Image.new('RGBA', (int(W*S), int(H*S)), (0, 0, 0, 0)); d = ImageDraw.Draw(big)
    # 上を少し暗く（文字を読みやすく）
    grad = Image.new('L', (1, big.height))
    for y in range(big.height): grad.putpixel((0, y), int(150*max(0, 1-y/900)))
    dark = Image.new('RGBA', big.size, (20, 12, 8, 255)); dark.putalpha(grad.resize(big.size))
    big = Image.alpha_composite(big, dark); d = ImageDraw.Draw(big)
    fr = F(BK, 30); rt = '✂ 時短術'; rw = text_w(d, rt, fr) + 50
    rx = (big.width-rw)//2; d.rounded_rectangle((rx, 120, rx+rw, 176), 10, fill=RED); d.text((rx+25, 125), rt, font=fr, fill=(255, 255, 255))
    lines = [('トイプードルの', F(BK, 46), (255, 255, 255)), ('マッシュの', F(BK, 120), (255, 255, 255)), ('マズル', F(BK, 120), ORANGE)]
    y = 210
    for t, f, c in lines:
        w = text_w(d, t, f)
        d.text(((big.width-w)//2, y), t, font=f, fill=c, stroke_width=4 if f.size > 60 else 2, stroke_fill=(40, 25, 15))
        y += int(f.size*1.18)
    sub = 'マズル13mm・アタッチメントで'; fsub = F(BK, 40); w = text_w(d, sub, fsub)
    d.text(((big.width-w)//2, y+10), sub, font=fsub, fill=(255, 255, 255), stroke_width=3, stroke_fill=(40, 25, 15))
    return big.resize((W, H), Image.LANCZOS)

def frame(src, t, path):
    run(f'ffmpeg -v error -y -ss {t} -i {V[src]} -frames:v 1 {path}')

def panel_end(imgs, labels, head, save, follow):
    """クリーム地に BEFORE/AFTER を並べる最後の画面"""
    big = Image.new('RGB', (int(W*S), int(H*S)), CREAM); d = ImageDraw.Draw(big)
    fr = F(BK, 28); rt = '✂ 時短術'; rw = text_w(d, rt, fr)+40; rx = (big.width-rw)//2
    d.rounded_rectangle((rx, 160, rx+rw, 210), 10, fill=RED); d.text((rx+20, 164), rt, font=fr, fill=(255, 255, 255))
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
SC = [
 ('title', 'v2', 98.0, 1.0, 113.0, 2.6, '', '', '', 'トイプードルの、マッシュ。マズルは、13ミリの、アタッチメントで。'),
 ('still', 'v1', 3.8, 1.0, 0, 2.4, 'BEFORE：場所ごとにミリ数を決める', '目周り・リップ2mm／頭25mm／マズル13mm／あご下6mm', '', '場所ごとに、ミリ数を、先に決めて刈ります。'),
 ('clip', 'v1', 4.2, 2.0, 33.0, 3.0, '① 目周り 2mm', '目のまわりをすっきり', '2mm', 'まず、目のまわりは、2ミリ。'),
 ('clip', 'v1', 38.2, 2.0, 43.6, 2.6, '② リップ 2mm', '口のまわりを短く', '2mm', 'リップも、2ミリ。'),
 ('clip', 'v1', 50.0, 2.0, 77.0, 4.0, '③ 頭頂部 25mm', 'マッシュの、大きめの頂点', '25mm', '頭のてっぺんは、25ミリ。マッシュの、大きめの頂点に。'),
 ('clip', 'v1', 83.0, 2.0, 105.0, 3.0, '④ ネック 13mm', '首まわり', '13mm', 'ネックは、13ミリ。'),
 ('clip', 'v1', 110.2, 2.0, 119.9, 3.0, '⑤ あご下 6mm', 'マッシュのあご下', '6mm', 'あご下は、6ミリ。'),
 ('clip', 'v3', 14.2, 2.0, 60.0, 4.0, '⑥ マズル・あご下サイド 13mm', '輪郭を作る', '13mm', 'マズルと、あご下のサイドは、13ミリ。'),
 ('clip', 'v3', 66.2, 2.0, 85.0, 3.0, '⑦ マズルサイド 13mm', '横から見た丸み', '13mm', 'マズルのサイドも、13ミリ。'),
 ('clip', 'v3', 90.2, 2.0, 119.9, 3.0, '⑧ 目の上 6mm', '目にかからない長さに', '6mm', '目の上は、6ミリ。'),
 ('compare', None, 0, 1.0, 0, 3.0, '', '', '', 'アタッチメント、かけ終わりました。'),
 ('clip', 'v2', 14.2, 1.25, 23.5, 3.6, '⑨ ハサミ：目にかかる毛', 'シザーリング', '✂ ハサミ', 'ここからハサミ。まず、目にかかる毛をカット。'),
 ('clip', 'v2', 26.2, 1.25, 35.5, 4.6, '⑩ ハサミ：マズル', 'パックリ割れるので、真ん中から分けてコーミング', '✂ ハサミ', 'マズルは、ぱっくり割れるので、真ん中から分けて、コーミング。'),
 ('clip', 'v2', 40.2, 1.25, 77.5, 4.0, '⑪ ハサミ：あご下から切り上げ', '幅は、目じりが目安', '✂ ハサミ', 'あご下から切り上げて、幅は、目じりを目安に。'),
 ('clip', 'v2', 80.2, 1.25, 91.5, 3.0, '⑫ ハサミ：バランスを調整', '最後に全体を見て', '✂ ハサミ', '最後に、バランスを、調整します。'),
 ('end', None, 0, 1.0, 0, 6.0, '', '', '', '保存して、次のカットで見返してね。'),
]

def build(final_kind):
    segs = []
    os.makedirs(f'{OUT}/f', exist_ok=True)
    frame('v1', 3.8, f'{OUT}/f/before.png')
    frame('v2', 8.6, f'{OUT}/f/attach.png')
    frame('v2', 104.0, f'{OUT}/f/after.png')
    for i, (k, src, st, sp, lim, mn, ti, sub, pill, vo) in enumerate(SC):
        wav = f'{OUT}/vo{i:02d}.wav'; dv = tts(vo, wav)
        dur = max(mn, dv + 0.45)
        seg = f'{OUT}/s{i:02d}_{final_kind}.mkv'
        if k in ('clip', 'title'):
            raw = dur*sp
            if lim and st + raw > lim:
                print('上限をこえる', i, st+raw, lim); raw = lim - st; dur = raw/sp
            ov = overlay_title() if k == 'title' else overlay_label(ti, sub, pill)
            ov.save(f'{OUT}/ov{i:02d}.png')
            vf = f'[0:v]trim=start={st}:duration={raw},setpts=(PTS-STARTPTS)/{sp},fps=30,scale={W}:{H}[v];[v][1:v]overlay=0:0,format=yuv444p[o]'
            run(f'ffmpeg -v error -y -i {V[src]} -i {OUT}/ov{i:02d}.png -i {wav} -filter_complex "{vf};[2:a]apad,atrim=0:{dur}[a]" -map "[o]" -map "[a]" -t {dur} -c:v libx264 -qp 0 -preset ultrafast -c:a pcm_s16le -ar 48000 {seg}')
        else:
            if k == 'still':
                base = Image.open(f'{OUT}/f/before.png').convert('RGBA')
                img = Image.alpha_composite(base, overlay_label(ti, sub, pill)).convert('RGB')
            elif k == 'compare':
                img = panel_compare([f'{OUT}/f/before.png', f'{OUT}/f/attach.png'], ['刈る前', 'アタッチメントの後'], 'アタッチメント、かけ終わり')
            else:
                img = panel_end([f'{OUT}/f/before.png', f'{OUT}/f/attach.png', f'{OUT}/f/after.png'], ['刈る前', 'アタッチメント後', '仕上げ'],
                                'トイプードルのマッシュ', '保存して、次のカットで見返してね', final_kind == 'ig')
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
