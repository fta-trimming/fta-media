# 12/16 カット中心リール「チワワの足回り｜バリカン主体 vs ハサミだけ」
# 左：足裏とフチはミニバリカン、甲は3mmのバリカン（バリカン主体）／右：ハサミだけ
# 元動画は 720x1280（約2Mbps）。引きのばさず、元の画素のまま 360x960 を切り出して左右に並べる。
# 文字は 1080 幅で描いて 720 に縮めて重ねる。途中はロスレス、最後に1回だけ書き出す。
import sys, os, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cut_reel_1214'))
from lib1214 import F, BK, BD, MD, text_w, ribbon, run, tts, CREAM, BROWN, YEL, ORANGE, RED
from PIL import Image, ImageDraw, ImageFilter
import cv2, numpy as np
from track import track, CWS

W, H, S = 720, 1280, 1.5
OUT = 'out'; os.makedirs(OUT, exist_ok=True)
V = {'L': 'src/L1.mp4', 'R': 'src/R1.mp4'}
CW, CH, TOP = 360, 853, 170   # 片側の窓（元の 540x1280 を 2/3 に縮めて表示）と、上の帯の高さ
# 12/16 13:32 藤原さん「枠からカットしているところが消えたりするのでそうならないように」
# → 窓を広げ（元の幅720のうち540・高さは全部）、足・手・道具を追いかけて窓を左右に動かす（track.py）
WHITE = (255, 255, 255)

def band(d, big, y, h, fill):
    d.rectangle((0, y, big.width, y+h), fill=fill)

def overlay(step, lt, rt, head='チワワの足回り', sub='バリカン主体 vs ハサミだけ'):
    big = Image.new('RGBA', (int(W*S), int(H*S)), (0, 0, 0, 0)); d = ImageDraw.Draw(big)
    # 上の帯（題は小さく1行＋左右の名前）
    band(d, big, 0, int(TOP*S), (35, 26, 23, 255))
    f1 = F(BK, 50); t = head; w = text_w(d, t, f1); d.text(((big.width-w)//2, 22), t, font=f1, fill=WHITE)
    f2 = F(BD, 30); w = text_w(d, sub, f2); d.text(((big.width-w)//2, 100), sub, font=f2, fill=YEL)
    # 左右の名前の札
    fl = F(BK, 34)
    for i, (lab, col, tc) in enumerate([('バリカン主体', YEL, BROWN), ('ハサミだけ', CREAM, BROWN)]):
        cx = int((i*CW + CW/2)*S); lw = text_w(d, lab, fl)+50; y = int(TOP*S)+18
        d.rounded_rectangle((cx-lw//2, y, cx+lw//2, y+60), 30, fill=col)
        d.text((cx-lw//2+25, y+4), lab, font=fl, fill=tc)
    # まん中の線
    d.rectangle((int(CW*S)-3, int(TOP*S), int(CW*S)+3, int((TOP+CH)*S)), fill=(35, 26, 23, 255))
    # 下の帯：工程と左右のひとこと
    yb = int((TOP+CH)*S); band(d, big, yb, big.height-yb, (35, 26, 23, 255))
    if step:
        fs = F(BK, 40); w = text_w(d, step, fs)+60
        d.rounded_rectangle(((big.width-w)//2, yb-34, (big.width+w)//2, yb+30), 32, fill=RED)
        d.text(((big.width-w)//2+30, yb-30), step, font=fs, fill=WHITE)
    for i, tt in enumerate([lt, rt]):
        if not tt: continue
        lines = tt.split('／'); fz = F(BK, 36)
        for k, ln in enumerate(lines):
            f = fz
            while text_w(d, ln, f) > CW*S-40: f = F(BK, f.size-2)
            cx = int((i*CW + CW/2)*S); w = text_w(d, ln, f)
            d.text((cx-w//2, yb+52+k*50), ln, font=f, fill=YEL if i == 0 else WHITE)
    return big.resize((W, H), Image.LANCZOS)

def overlay_point():
    """止めて解説：ハサミが苦手なら、バリカン主体でOK"""
    big = Image.new('RGBA', (int(W*S), int(H*S)), (0, 0, 0, 0)); d = ImageDraw.Draw(big)
    x0, y0, x1, y1 = 60, 470, big.width-60, 1460
    sh = Image.new('RGBA', big.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x0, y0+10, x1, y1+10), 40, fill=(0, 0, 0, 120))
    big = Image.alpha_composite(big, sh.filter(ImageFilter.GaussianBlur(14))); d = ImageDraw.Draw(big)
    d.rounded_rectangle((x0, y0, x1, y1), 40, fill=(35, 26, 23, 238))
    fr = F(BK, 34); t = 'POINT'; w = text_w(d, t, fr)+60
    d.rounded_rectangle(((big.width-w)//2, y0+40, (big.width+w)//2, y0+100), 30, fill=RED); d.text(((big.width-w)//2+30, y0+44), t, font=fr, fill=WHITE)
    fa = F(BK, 58)
    for k, ln in enumerate(['ハサミが苦手なら', 'バリカン主体でOK']):
        w = text_w(d, ln, fa); d.text(((big.width-w)//2, y0+140+k*84), ln, font=fa, fill=YEL if k == 1 else WHITE)
    rows = [('長さは、', '3mmの刃', 'が決めてくれる'),
            ('', '再現性', 'が高い'),
            ('（だれがやっても', '同じ仕上がり', 'に）')]
    fb = F(BD, 40); y = y0+370
    for a, b, c in rows:
        tot = text_w(d, a, fb)+text_w(d, b, fb)+text_w(d, c, fb); x = (big.width-tot)//2
        for s, col in ((a, WHITE), (b, YEL), (c, WHITE)):
            d.text((x, y), s, font=fb, fill=col); x += text_w(d, s, fb)
        y += 78
    fc = F(MD, 32)
    for ln in ['ハサミは、刃先の動かし方で', '仕上がりが変わりやすい']:
        w = text_w(d, ln, fc); d.text(((big.width-w)//2, y+30), ln, font=fc, fill=(220, 210, 195)); y += 52
    return big.resize((W, H), Image.LANCZOS)

def panel_end(lp, rp):
    big = Image.new('RGB', (int(W*S), int(H*S)), CREAM); d = ImageDraw.Draw(big)
    ribbon(d, big.width//2, 110, '✂ チワワの足回り', F(BK, 38))
    fh = F(BK, 52); h = 'バリカン主体 vs ハサミだけ'; w = text_w(d, h, fh); d.text(((big.width-w)//2, 215), h, font=fh, fill=BROWN)
    cw = (big.width-80-22)//2; ch = int(cw*1.45); y0 = 340
    for i, (p, lb) in enumerate(zip([lp, rp], ['バリカン主体', 'ハサミだけ'])):
        # 12/16 13:45 藤原さん「最後の比較の画像が位置が真ん中じゃ無い」→ 元の動画から、足をまん中に同じ大きさで切りぬく
        src, t, cx, cy = (('L', 132.0, 195, 440), ('R', 191.0, 405, 475))[i]
        cap = cv2.VideoCapture(V[src]); cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(t*30))); ok, fr = cap.read()
        cw0 = 420; ch0 = int(cw0*ch/cw); x0 = max(0, min(720-cw0, cx-cw0//2)); y0c = max(0, min(1280-ch0, cy-ch0//2))
        im = Image.fromarray(cv2.cvtColor(fr[y0c:y0c+ch0, x0:x0+cw0], cv2.COLOR_BGR2RGB)).resize((cw, ch), Image.LANCZOS)
        mask = Image.new('L', (cw, ch), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, cw, ch), 18, fill=255)
        x = 40+i*(cw+22); big.paste(im, (x, y0), mask)
        fl = F(BK, 30); lw = text_w(d, lb, fl)+40
        d.rounded_rectangle((x+(cw-lw)//2, y0-24, x+(cw+lw)//2, y0+26), 16, fill=YEL if i == 0 else BROWN)
        d.text((x+(cw-lw)//2+20, y0-22), lb, font=fl, fill=BROWN if i == 0 else WHITE)
    y = y0+ch+44
    bw = big.width-120; bx = 60; bh = 156
    d.rounded_rectangle((bx, y, bx+bw, y+bh), 26, fill=BROWN)
    f1 = F(BK, 46); t1 = 'ハサミが苦手なら'; w = text_w(d, t1, f1); d.text(((big.width-w)//2, y+18), t1, font=f1, fill=WHITE)
    t2 = 'バリカン主体でOK'; w = text_w(d, t2, f1); d.text(((big.width-w)//2, y+80), t2, font=f1, fill=YEL)
    y += bh+44
    fs = F(BD, 36); save = '保存して、次のカットで見返してね'; w = text_w(d, save, fs); d.text(((big.width-w)//2, y), save, font=fs, fill=BROWN)
    y += 76; fb = F(BD, 28); t1 = 'フォローで次の回も届きます'; t2 = '@naohide_fujiwara'
    bw = max(text_w(d, t1, fb), text_w(d, t2, fb))+120; bx = (big.width-bw)//2
    d.rounded_rectangle((bx, y, bx+bw, y+100), 18, fill=WHITE)
    d.rounded_rectangle((bx+18, y+22, bx+74, y+78), 14, fill=(214, 41, 118)); d.rounded_rectangle((bx+30, y+34, bx+62, y+66), 9, outline=WHITE, width=4); d.ellipse((bx+38, y+42, bx+54, y+58), outline=WHITE, width=4)
    d.text((bx+92, y+12), t1, font=fb, fill=BROWN); d.text((bx+92, y+52), t2, font=F(BK, 28), fill=(214, 41, 118))
    # 画面の上下まん中にそろえる
    top_, bot_ = 70, y+100; off = (big.height - bot_ - top_)//2
    nb = Image.new('RGB', big.size, CREAM); nb.paste(big.crop((0, 0, big.width, bot_+10)), (0, off))
    return nb.resize((W, H), Image.LANCZOS)

# (種類, 左(開始,終わり,速さ,x,y), 右(…), 工程, 左のひとこと, 右のひとこと, 声)
SC = [
 ('pair', (127.0, 133.0, 1.0, 180, 80), (186.0, 192.0, 1.0, 290, 160), '仕上がりは？', 'バリカン主体', 'ハサミだけ',
  'チワワの足回り。左はバリカン主体、右はハサミだけで仕上げました。'),
 ('pair', (14.0, 30.0, 2.0, 160, 120), (12.0, 28.0, 2.0, 100, 80), '① 足裏', 'ミニバリカン', 'ハサミ',
  'まず足裏。左はミニバリカン、右はハサミで、肉球からはみ出た毛を取ります。'),
 ('pair', (78.0, 90.0, 2.0, 120, 0), (62.0, 74.0, 2.0, 200, 100), '② 足のフチ', 'ミニバリカンで／フチを刈る', 'ハサミで／丸く切り回す',
  '次に足のフチ。左はミニバリカンで刈るだけ。右はハサミで、丸く切り回します。'),
 ('pair', (48.0, 64.0, 2.0, 20, 0), (92.0, 108.0, 2.0, 200, 0), '③ 甲', '3mmのバリカン', 'セニングで／なじませる',
  '甲は、左が3ミリのバリカン。右はセニングで、段差をなじませます。'),
 ('point', (132.0, 0, 0, 180, 80), (191.0, 0, 0, 290, 160), '', '', '',
  '仕上がりは、ほとんど同じ。ハサミが苦手なトリマーさんは、バリカン主体でオーケー。長さは3ミリの刃が決めてくれるので、さいげんせい、だれがやっても同じ仕上がりになりやすいです。'),
 ('end', None, None, '', '', '', '保存して、次のカットで見返してね。'),
]

def still(src, t, x, y, path):
    _, xs, *_ = track(V[src], t-1.0, t+0.5, 1.0)
    xi = int(round(xs[30]))
    cap = cv2.VideoCapture(V[src]); cap.set(cv2.CAP_PROP_POS_FRAMES, int(round(t*30))); ok, fr = cap.read()
    fr = cv2.resize(fr[:, xi:xi+CWS], (CW, CH), interpolation=cv2.INTER_AREA); cv2.imwrite(path, fr)

def frames_gen(path, need, xs):
    cap = cv2.VideoCapture(path); pos = need[0]; cap.set(cv2.CAP_PROP_POS_FRAMES, pos); ok, fr = cap.read()
    for n, x in zip(need, xs):
        while pos < n:
            ok2, f2 = cap.read()
            if ok2: fr = f2
            pos += 1
        xi = int(round(x)); yield cv2.resize(fr[:, xi:xi+CWS], (CW, CH), interpolation=cv2.INTER_AREA)

def build():
    segs = []
    for i, (k, l, r, step, lt, rt, vo) in enumerate(SC):
        seg = f'{OUT}/s{i:02d}.mkv'; wav = f'{OUT}/vo{i:02d}.wav'; dv = tts(vo, wav)
        if k == 'pair':
            dl = (l[1]-l[0])/l[2]; dr = (r[1]-r[0])/r[2]; dur = min(dl, dr)
            if dur < dv+0.3: raise SystemExit(f'声が長い {i} {dur:.1f} {dv:.1f}')
            ov = overlay(step, lt, rt); ov.save(f'{OUT}/ov{i:02d}.png')
            nl, xl, *_ = track(V['L'], l[0], l[1], l[2]); nr, xr, *_ = track(V['R'], r[0], r[1], r[2])
            nf = int(round(dur*30)); nl, xl, nr, xr = nl[:nf], xl[:nf], nr[:nf], xr[:nf]
            ova = np.array(ov.convert('RGBA'))[..., [2, 1, 0, 3]].astype(np.uint16)
            a = ova[..., 3:4]; ovc = ova[..., :3] * a; inv = 255 - a
            p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -i {wav} -filter_complex "[1:a]apad,atrim=0:{nf/30}[aa]" -map 0:v -map "[aa]" -t {nf/30} -vf format=yuv444p -c:v libx264 -qp 0 -preset ultrafast -c:a pcm_s16le -ar 48000 {seg}', shell=True, stdin=subprocess.PIPE)
            base = np.zeros((H, W, 3), np.uint8); base[:] = (0x17, 0x1a, 0x23)
            for fa, fb in zip(frames_gen(V['L'], nl, xl), frames_gen(V['R'], nr, xr)):
                fr = base.copy(); fr[TOP:TOP+CH, :CW] = fa; fr[TOP:TOP+CH, CW:] = fb
                out = ((fr.astype(np.uint16) * inv + ovc + 127) // 255).astype(np.uint8)
                p.stdin.write(out.tobytes())
            p.stdin.close(); p.wait(); dur = nf/30
        elif k == 'point':
            dur = dv+1.0
            still('L', l[0], l[3], l[4], f'{OUT}/pl.png'); still('R', r[0], r[3], r[4], f'{OUT}/pr.png')
            bg = Image.new('RGB', (W, H), BROWN)
            bg.paste(Image.open(f'{OUT}/pl.png'), (0, TOP)); bg.paste(Image.open(f'{OUT}/pr.png'), (CW, TOP))
            bg = bg.filter(ImageFilter.GaussianBlur(3)).convert('RGBA')
            bg = Image.alpha_composite(bg, overlay('', '', '')); bg = Image.alpha_composite(bg, overlay_point())
            bg.convert('RGB').save(f'{OUT}/st{i:02d}.png')
            run(f'ffmpeg -v error -y -loop 1 -framerate 30 -i {OUT}/st{i:02d}.png -i {wav} -filter_complex "[1:a]apad,atrim=0:{dur}[a]" -map 0:v -map "[a]" -t {dur} -vf format=yuv444p -c:v libx264 -qp 0 -preset ultrafast -c:a pcm_s16le -ar 48000 {seg}')
        else:
            dur = max(6.0, dv+1.5)
            img = panel_end(f'{OUT}/pl.png', f'{OUT}/pr.png'); img.save(f'{OUT}/st{i:02d}.png')
            run(f'ffmpeg -v error -y -loop 1 -framerate 30 -i {OUT}/st{i:02d}.png -i {wav} -filter_complex "[1:a]apad,atrim=0:{dur}[a]" -map 0:v -map "[a]" -t {dur} -vf format=yuv444p -c:v libx264 -qp 0 -preset ultrafast -c:a pcm_s16le -ar 48000 {seg}')
        segs.append((seg, dur)); print(i, round(dur, 1), round(dv, 1), flush=True)
    with open(f'{OUT}/list.txt', 'w') as f:
        for s_, _ in segs: f.write(f"file '{os.path.abspath(s_)}'\n")
    run(f'ffmpeg -v error -y -f concat -safe 0 -i {OUT}/list.txt -c:v libx264 -crf 14 -preset slow -profile:v high -tune film -x264-params keyint=60:min-keyint=30 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart {OUT}/reel.mp4')
    print('total', round(sum(d for _, d in segs), 1))

if __name__ == '__main__':
    build()
