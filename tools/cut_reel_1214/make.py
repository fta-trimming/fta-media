# 12/14 カット中心リール「チワワの全身バリカン」（次は足回りへ続く）
# 元動画は 720x1280（約2Mbps）。引きのばさず 720 のまま作る（文字は 1080 で描いて 720 に縮めて重ねる）
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib1214 import *
from PIL import Image, ImageDraw, ImageFilter

DOG = 'dog/dog_{}.png'
YEL = (246, 215, 122)

def overlay_title():
    big = Image.new('RGBA', (int(W*S), int(H*S)), (0, 0, 0, 0))
    sh = Image.new('RGBA', big.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    d = ImageDraw.Draw(big)
    ribbon(d, big.width//2, 70, '✂ 全身バリカン', F(BK, 46))
    rows = [(200, [('チワワの', (255, 255, 255))], F(BK, 56)),
            (285, [('全身', ORANGE), ('バリカン', (255, 255, 255))], F(BK, 124)),
            (440, [('毛流に沿って、場所ごとに', (255, 255, 255))], F(BK, 44))]
    for y, parts, f in rows:
        tot = sum(text_w(d, t, f) for t, _ in parts); x = (big.width - tot)//2
        for t, _ in parts:
            ds.text((x+4, y+6), t, font=f, fill=(0, 0, 0, 170)); x += text_w(d, t, f)
    big = Image.alpha_composite(big, sh.filter(ImageFilter.GaussianBlur(6))); d = ImageDraw.Draw(big)
    for y, parts, f in rows:
        tot = sum(text_w(d, t, f) for t, _ in parts); x = (big.width - tot)//2
        for t, c in parts:
            d.text((x, y), t, font=f, fill=c); x += text_w(d, t, f)
    return big.resize((W, H), Image.LANCZOS)

def panel_next(before, after):
    """最後：刈る前・仕上がり＋「次は足回り」＋保存・フォロー"""
    big = Image.new('RGB', (int(W*S), int(H*S)), CREAM); d = ImageDraw.Draw(big)
    ribbon(d, big.width//2, 120, '✂ 全身バリカン', F(BK, 36))
    head = 'チワワの全身バリカン'
    fh = F(BK, 50); w = text_w(d, head, fh); d.text(((big.width-w)//2, 215), head, font=fh, fill=BROWN)
    cw = (big.width-80-22)//2; ch = int(cw*1.55); y0 = 345
    for i, (p, lb) in enumerate(zip([before, after], ['刈る前', '仕上がり'])):
        im = Image.open(p).convert('RGB'); iw, ih = im.size; r = cw/ch
        nh = int(iw/r); top = int((ih-nh)*0.45); im = im.crop((0, top, iw, top+nh)).resize((cw, ch), Image.LANCZOS)
        mask = Image.new('L', (cw, ch), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, cw, ch), 18, fill=255)
        x = 40+i*(cw+22); big.paste(im, (x, y0), mask)
        fl = F(BK, 28); lw = text_w(d, lb, fl)+36
        d.rounded_rectangle((x+(cw-lw)//2, y0-22, x+(cw+lw)//2, y0+24), 14, fill=BROWN if i == 0 else ORANGE)
        d.text((x+(cw-lw)//2+18, y0-20), lb, font=fl, fill=(255, 255, 255))
    y = y0 + ch + 50
    # 次は足回り
    bw = big.width - 120; bx = 60; bh = 150
    d.rounded_rectangle((bx, y, bx+bw, y+bh), 26, fill=BROWN)
    f1 = F(BD, 30); f2 = F(BK, 58)
    t1 = '次回'; t2 = 'チワワの足回り ▶'
    w1 = text_w(d, t1, f1) + 36
    d.rounded_rectangle((bx+34, y+24, bx+34+w1, y+70), 14, fill=YEL); d.text((bx+52, y+26), t1, font=f1, fill=BROWN)
    d.text((bx+34, y+76), t2, font=f2, fill=(255, 255, 255))
    y += bh + 40
    fs = F(BD, 34); save = '保存して、次のカットで見返してね'; w = text_w(d, save, fs); d.text(((big.width-w)//2, y), save, font=fs, fill=BROWN)
    y += 76; fb = F(BD, 28); t1 = 'フォローで足回りの回も届きます'; t2 = '@naohide_fujiwara'
    bw = max(text_w(d, t1, fb), text_w(d, t2, fb)) + 120; bx = (big.width-bw)//2
    d.rounded_rectangle((bx, y, bx+bw, y+100), 18, fill=(255, 255, 255))
    d.rounded_rectangle((bx+18, y+22, bx+74, y+78), 14, fill=(214, 41, 118)); d.rounded_rectangle((bx+30, y+34, bx+62, y+66), 9, outline=(255, 255, 255), width=4); d.ellipse((bx+38, y+42, bx+54, y+58), outline=(255, 255, 255), width=4)
    d.text((bx+92, y+12), t1, font=fb, fill=BROWN); d.text((bx+92, y+52), t2, font=F(BK, 28), fill=(214, 41, 118))
    return big.resize((W, H), Image.LANCZOS)

# 場面： (種類, [(元, 開始, 終わり)...], 速さ, 題, 一言, 札, 図, 声)
SC = [
 ('title', [('b', 6.2, 10.4)], 1.0, '', '', '', None, 'チワワの全身バリカン。毛流に沿って、場所ごとに刈ります。'),
 ('clip', [('a', 20.0, 34.0)], 2.0, '① 首', '後頭部より少し下〜あごのラインを結ぶ', 'バリカン', 'neck', '首は、後頭部より少し下から、あごのラインを結んだところを刈ります。'),
 ('clip', [('b', 3.0, 6.0), ('b', 42.0, 56.0)], 2.0, '② ボディ', '頭から放射状の毛流に沿って', 'バリカン', 'body', 'ボディは、頭から放射状に流れる毛流に沿って刈ります。'),
 ('clip', [('b', 86.0, 102.0)], 2.0, '③ 脇', '前足を上げて、毛流に沿って', 'バリカン', 'armpit', '脇は、前足を上げて、毛流に沿って刈ります。'),
 ('clip', [('b', 114.0, 131.0)], 2.0, '④ 脇の筋に注意', '筋とは逆の方向に、向きを変える', 'バリカン', 'armpit', '足を上げると、脇に筋が出るので、刃が入らないように、筋とは逆の方向に、向きを変えます。'),
 ('clip', [('b', 135.6, 150.8)], 2.0, '⑤ 前肢', '手根球などに気をつけて', 'バリカン', 'front', '前肢は、手根球などに、気をつけて刈ります。'),
 ('clip', [('b', 164.0, 181.0)], 2.0, '⑥ 後肢', 'タックアップに刃が入らないように', 'バリカン', 'hind', '後肢は、タックアップに、刃が入らないように刈ります。'),
 ('clip', [('b', 200.0, 216.0)], 2.0, '⑦ 飛節', '向きを変えて刈る', 'バリカン', 'hock', '飛節は、刃が入らないように、向きを変えて刈ります。'),
 ('clip', [('b', 262.0, 279.0)], 2.0, '⑧ お腹', '真ん中の筋は、斜めに刈る', 'バリカン', 'belly', 'お腹は、真ん中に筋が出やすいので、斜めに刈ると良いです。'),
 ('clip', [('b', 296.2, 299.6)], 1.0, '仕上がり', '全身、毛流に沿ってすっきり', '', None, '全身バリカン、仕上がりです。'),
 ('end', [], 1.0, '', '', '', None, '次は、足回りに続きます。保存して、次のカットで見返してね。'),
]
BLACK = {'a': [(1.75, 4.5), (117.5, 119.5)], 'b': [(0, 2.95), (80.75, 83.5), (110.75, 113.5), (132.25, 135.0), (151.5, 154.25), (192.0, 194.75), (247.0, 249.75)]}

def no_black(src, a, b):
    for x, y in BLACK[src]:
        if a < y + 0.05 and b > x - 0.05: raise SystemExit(f'黒い札にかかる {src} {a}-{b}')

def tts(text, path):
    run(f'python3 /home/claude/fm/tools/voicevox/tts.py "{text}" {path} 1.15 metan')
    return float(subprocess.check_output(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {path}', shell=True))

def build(kind):
    os.makedirs(f'{OUT}/f', exist_ok=True)
    run(f'ffmpeg -v error -y -ss 6.5 -i {V["b"]} -frames:v 1 {OUT}/f/before.png')
    run(f'ffmpeg -v error -y -ss 1.2 -i {V["a"]} -frames:v 1 {OUT}/f/after.png')
    segs = []
    for i, (k, rngs, sp, ti, sub, pill, dg, vo) in enumerate(SC):
        seg = f'{OUT}/s{i:02d}_{kind}.mkv'
        wav = f'{OUT}/vo{i:02d}.wav'; dv = tts(vo, wav)
        if k in ('clip', 'title'):
            for src, a, b in rngs: no_black(src, a, b)
            dur = sum((b - a)/sp for _, a, b in rngs)
            if dur < dv + 0.3: raise SystemExit(f'声が長い {i} 映像{dur:.1f} 声{dv:.1f}')
            ov = overlay_title() if k == 'title' else overlay_label(ti, sub, pill, DOG.format(dg) if dg else None)
            ov.save(f'{OUT}/ov{i:02d}.png')
            ins = ''.join(f' -i {V[src]}' for src, _, _ in rngs)
            parts = ''.join(f'[{j}:v]trim=start={a}:end={b},setpts=(PTS-STARTPTS)/{sp},fps=30,scale={W}:{H},setsar=1[p{j}];' for j, (src, a, b) in enumerate(rngs))
            n = len(rngs)
            cat = ''.join(f'[p{j}]' for j in range(n)) + f'concat=n={n}:v=1:a=0[v];'
            vf = parts + cat + f'[v][{n}:v]overlay=0:0,format=yuv444p[o];[{n+1}:a]apad,atrim=0:{dur}[aa]'
            run(f'ffmpeg -v error -y{ins} -i {OUT}/ov{i:02d}.png -i {wav} -filter_complex "{vf}" -map "[o]" -map "[aa]" -t {dur} -c:v libx264 -qp 0 -preset ultrafast -c:a pcm_s16le -ar 48000 {seg}')
        else:
            dur = max(6.5, dv + 1.2)
            img = panel_next(f'{OUT}/f/before.png', f'{OUT}/f/after.png')
            img.save(f'{OUT}/st{i:02d}_{kind}.png')
            run(f'ffmpeg -v error -y -loop 1 -framerate 30 -i {OUT}/st{i:02d}_{kind}.png -i {wav} -filter_complex "[1:a]apad,atrim=0:{dur}[a]" -map 0:v -map "[a]" -t {dur} -vf format=yuv444p -c:v libx264 -qp 0 -preset ultrafast -c:a pcm_s16le -ar 48000 {seg}')
        segs.append((seg, dur)); print(i, round(dur, 1), 'voice', round(dv, 1), flush=True)
    with open(f'{OUT}/list_{kind}.txt', 'w') as f:
        for s_, _ in segs: f.write(f"file '{os.path.abspath(s_)}'\n")
    out = f'{OUT}/reel_{kind}.mp4'
    run(f'ffmpeg -v error -y -f concat -safe 0 -i {OUT}/list_{kind}.txt -c:v libx264 -crf 14 -preset slow -profile:v high -tune film -x264-params keyint=60 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart {out}')
    print(kind, round(sum(d for _, d in segs), 1), 's')

if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'ig')
