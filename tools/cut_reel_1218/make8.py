# 12/18 カット中心リール「ポメラニアンのアンダーライン」
# 12/17 9:21 藤原さん「ポメラニアンのアンダーラインのカットを編集してある動画と内容は同じになる様に あなたなりのアレンジで作って」
# 元動画は LINE 経由の 720x1280（約2Mbps）。引きのばさず 720 のまま作る。文字は 1080 で描いて 720 に縮めて重ねる。
import subprocess, os, wave, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, S = 720, 1280, 1.5
BK = '/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
BD = '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
MD = '/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc'
def F(p, s): return ImageFont.truetype(p, int(s), index=0)
CREAM = (243, 237, 227); BROWN = (35, 26, 23); YEL = (246, 215, 122); RED = (214, 52, 52); WHITE = (255, 255, 255)
V = {k: f'src/{k}.mp4' for k in ('r1', 'r2', 'r3', 'r4', 'ref')}
import json, numpy as np, cv2
ARR = json.load(open('n/arrows.json'))
AKEY = {'s1': 'A', 's2': 'B', 's3': 'C', 's4': 'D', 's5': 'E', 's5b': 'F', 's6': 'G'}
PINK = (255, 30, 90)
os.makedirs('out', exist_ok=True); os.makedirs('seg', exist_ok=True)
def run(c): subprocess.run(c, shell=True, check=True)
def tw(d, t, f): return d.textbbox((0, 0), t, font=f)[2]
def tts(text, path):
    run(f'python3 /home/claude/fm/tools/voicevox/tts.py "{text}" {path} 1.15 metan')
    with wave.open(path) as w: return w.getnframes()/w.getframerate()

def canvas(): return Image.new('RGBA', (int(W*S), int(H*S)), (0, 0, 0, 0))
def shadow_text(big, xy, text, f, fill, sw=10):
    sh = Image.new('RGBA', big.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text(xy, text, font=f, fill=(0, 0, 0, 170), stroke_width=sw, stroke_fill=(0, 0, 0, 170))
    big.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    ImageDraw.Draw(big).text(xy, text, font=f, fill=fill, stroke_width=3, stroke_fill=(60, 40, 30))
def top_title(big):
    f = F(BK, 40); d = ImageDraw.Draw(big); t = 'ポメラニアンのアンダーライン'
    shadow_text(big, ((big.width-tw(d, t, f))//2, 118), t, f, WHITE)
def pill(big, no, text, y=200):
    d = ImageDraw.Draw(big); f = F(BK, 50); w = tw(d, text, f) + 80 + (96 if no else 0); h = 96
    x = (big.width - w)//2
    sh = Image.new('RGBA', big.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x, y+8, x+w, y+h+8), 48, fill=(0, 0, 0, 80))
    big.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10))); d = ImageDraw.Draw(big)
    d.rounded_rectangle((x, y, x+w, y+h), 48, fill=CREAM+(245,))
    tx = x + 40
    if no:
        d.ellipse((x+14, y+12, x+86, y+84), fill=YEL); fn = F(BK, 46)
        d.text((x+50-tw(d, no, fn)//2, y+10), no, font=fn, fill=BROWN); tx = x + 110
    d.text((tx, y+14), text, font=f, fill=BROWN)
ORANGE = (240, 140, 40)
def stepbox(big, title, sub, y=105):
    d = ImageDraw.Draw(big); ft = F(BK, 50); fs = F(MD, 26)
    w = max(tw(d, title, ft), tw(d, sub, fs) if sub else 0) + 90; h = 96 + (42 if sub else 0); x = (big.width-w)//2
    sh = Image.new('RGBA', big.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x, y+8, x+w, y+h+8), 26, fill=(0, 0, 0, 70))
    big.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10))); d = ImageDraw.Draw(big)
    d.rounded_rectangle((x, y, x+w, y+h), 26, fill=(244, 239, 231, 242))
    d.text(((big.width-tw(d, title, ft))//2, y+12), title, font=ft, fill=BROWN)
    if sub: d.text(((big.width-tw(d, sub, fs))//2, y+90), sub, font=fs, fill=(110, 92, 80))
def arrow(big, pts, col=ORANGE, w=16):
    import numpy as np
    d = ImageDraw.Draw(big); P = [tuple(p) for p in pts]
    d.line(P, fill=WHITE, width=w+10, joint='curve'); d.line(P, fill=col, width=w, joint='curve')
    (x1, y1), (x2, y2) = P[-4], P[-1]; a = math.atan2(y2-y1, x2-x1); L = 52
    tri = [(x2+12*math.cos(a), y2+12*math.sin(a)), (x2-L*math.cos(a-0.5), y2-L*math.sin(a-0.5)), (x2-L*math.cos(a+0.5), y2-L*math.sin(a+0.5))]
    d.polygon(tri, fill=col, outline=WHITE, width=5)
def zakotsu(big, y, cx, sub=None):
    d = ImageDraw.Draw(big); k = 1.5; yy = y*k
    x = 0
    while x < big.width: d.line((x, yy, x+28, yy), fill=(214, 52, 52), width=6); x += 46
    d.ellipse((cx*k-14, yy-14, cx*k+14, yy+14), fill=(214, 52, 52), outline=WHITE, width=4)
    f = F(BK, 40); t = '座骨端'; w = tw(d, t, f)+44
    d.rounded_rectangle((cx*k-w//2, yy+30, cx*k+w//2, yy+96), 33, fill=(244, 239, 231, 245)); d.text((cx*k-w//2+22, yy+36), t, font=f, fill=(214, 52, 52))
    if sub:
        fs = F(BD, 28); ws = tw(d, sub, fs)+36
        d.rounded_rectangle((cx*k-ws//2, yy+104, cx*k+ws//2, yy+152), 24, fill=(35, 26, 23, 220)); d.text((cx*k-ws//2+18, yy+110), sub, font=fs, fill=WHITE)
def word_card(big, word, yomi, para, y=330):
    d = ImageDraw.Draw(big); fw = F(BK, 66); fy = F(BD, 28); fp = F(BD, 34)
    w = max(tw(d, word, fw), tw(d, para, fp)) + 90; h = 210; x = (big.width-w)//2
    d.rounded_rectangle((x, y, x+w, y+h), 30, fill=(35, 26, 23, 235))
    d.text(((big.width-tw(d, yomi, fy))//2, y+14), yomi, font=fy, fill=(230, 220, 205))
    d.text(((big.width-tw(d, word, fw))//2, y+46), word, font=fw, fill=YEL)
    d.text(((big.width-tw(d, para, fp))//2, y+148), para, font=fp, fill=WHITE)
def dotted(d, pts, col=YEL, w=12, dash=26, gap=16):
    import numpy as np
    P = np.array(pts, float); seg = np.hypot(*(P[1:]-P[:-1]).T); L = np.concatenate([[0], np.cumsum(seg)])
    s = 0.0
    while s < L[-1]:
        e = min(s+dash, L[-1]); q = [tuple(np.array([np.interp(t, L, P[:, 0]), np.interp(t, L, P[:, 1])])) for t in np.linspace(s, e, 6)]
        d.line(q, fill=col, width=w, joint='curve'); s = e + gap
def bez(p0, p1, p2, n=40):
    return [((1-t)**2*p0[0]+2*(1-t)*t*p1[0]+t*t*p2[0], (1-t)**2*p0[1]+2*(1-t)*t*p1[1]+t*t*p2[1]) for t in [i/n for i in range(n+1)]]
def label(big, xy, text, f=None, bg=YEL, fg=BROWN):
    d = ImageDraw.Draw(big); f = f or F(BK, 40); w = tw(d, text, f)+44; x, y = xy
    d.rounded_rectangle((x-w//2, y, x+w//2, y+66), 33, fill=bg+(250,)); d.text((x-w//2+22, y+6), text, font=f, fill=fg)
def save(big, p): big.resize((W, H), Image.LANCZOS).save(p)

# ---------- 場面 ----------
# (名前, 元, 開始, 終わり, 速さ, 声, 札の番号, 札の文字, 追加)
SC = [
 ('hook', 'r4', 172.0, 175.0, 1.0, 'ポメラニアンの、アンダーライン。', None, None, 'hook'),
 ('before', 'r2', 3.8, None, None, 'カット前です。', None, 'カット前', 'still'),
 ('s1', 'r1', 43.8, (1.5, [(43.8, 46.3), (53.5, 57.0)]), 1.25, 'まずは後ろから。ざこったん、つまりお尻の骨の出っぱりより下を、飛節に向かって、丸みを作りながら切ります。', '①', '', 'step'),
 ('p1', 'r1', 170.0, None, None, '外側は、ゆるやかなアーチになれば、大丈夫です。', None, 'POINT', 'arch'),
 ('s2', 'r1', 80.0, (1.5, [(80.0, 82.5), (109.5, 112.1)]), 1.25, '次に内側。毛を手前にかき出して、真ん中からひせつに向かって、切ります。', '②', '', 'step'),
 ('s3', 'r2', 10.2, (1.8, [(10.2, 10.6), (14.5, 19.5), (33.3, 37.3)]), 1.25, '横からは、目線をしっかり下げて、アンダーが見える位置で切ります。', '③', '', 'step'),
 ('p2', 'r4', 174.0, None, None, '後肢から前胸まで、1本のラインでつなぐイメージです。', None, 'POINT', 'line'),
 ('s4', 'r2', 98.2, (1.6, [(98.2, 101.7), (110.8, 115.3)]), 1.25, '前肢は、足を持って、およそ45度。足先から、ひじに向かって広がるように。', '④', '', 'step'),
 ('s5', 'r3', 64.2, (2.6, [(64.2, 65.7), (66.0, 69.0)]), 1.25, '前胸は、耳から前肢を結んだところを、境にします。', '⑤', '', 'step'),
 ('s5b', 'r3', 101.6, (1.8, [(101.6, 102.7), (115.5, 117.0), (143.3, 148.3)]), 1.25, '反対側も、同じ位置から境を決めます。', None, '', 'step'),
 ('s6', 'r3', 182.3, (1.5, [(182.3, 183.2), ('r4', 52.0, 55.0)]), 1.25, '胸骨端、つまり胸の骨のいちばん前を、いちばん高くして、アンダーまでつなげます。', '⑥', '', 'step'),
 ('fin', 'r4', 160.5, (0.0, [(160.5, 167.3)]), 1.0, '全体が、1本につながれば、大丈夫です。', None, '', 'step'),
 ('end', None, None, None, None, '保存して、次のカットで見返してね。', None, None, 'end'),
]
VOICEFIX = {'前胸': 'まえむね', '飛節': 'ひせつ', '胸骨端': 'きょうこつたん'}

TRACK = {  # 元の動画で読んだ ハサミの先の位置（秒, (x, y)）。矢印はこの順にのびる
 's1': [(33.0, (388, 206)), (33.75, (402, 350)), (34.5, (364, 512))],
 's2': [(102.5, (412, 640)), (104.0, (372, 712)), (106.0, (345, 800))],
 's3': [(21.9, (662, 500)), (22.5, (634, 618)), (22.9, (600, 695)), (23.4, (530, 732))],
 's4': [(120.6, (150, 560)), (121.2, (420, 566)), (123.0, (560, 515))],
 's5': [(79.3, (247, 190)), (79.7, (232, 500)), (80.3, (240, 860))],
 's6': [(61.0, (272, 380)), (62.0, (312, 478)), (62.5, (348, 640)), (65.0, (368, 790)), (68.4, (332, 862))],
}
def spline(pts, n=12):
    # 通る点をなめらかにつなぐ（Catmull-Rom）
    P = [pts[0]] + pts + [pts[-1]]; out = []
    for i in range(1, len(P)-2):
        p0, p1, p2, p3 = P[i-1], P[i], P[i+1], P[i+2]
        for k in range(n):
            t = k/n; t2, t3 = t*t, t*t*t
            out.append(tuple(0.5*((2*p1[j]) + (-p0[j]+p2[j])*t + (2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t2 + (-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t3) for j in (0, 1)))
    out.append(pts[-1]); return out
def track_arrow(big, name, ts):
    tr = TRACK.get(name)
    if not tr or ts < tr[0][0]: return
    times = [a for a, _ in tr]; pts = [p for _, p in tr]
    sp = spline(pts); segn = len(pts)-1
    # 時刻 → 線の上の位置（点と点のあいだは時間で割る）
    if ts >= times[-1]: u = segn
    else:
        for i in range(segn):
            if times[i] <= ts < times[i+1]: u = i + (ts-times[i])/(times[i+1]-times[i]); break
    m = max(2, int(round(u*12))+1)
    path = [(x*1.5, y*1.5) for x, y in sp[:m]]
    if len(path) < 4: path = [path[0]]*(4-len(path)) + path
    if math.hypot(path[-1][0]-path[0][0], path[-1][1]-path[0][1]) < 20: return
    arrow(big, path)
BOX = {'fin': ('仕上がり', '全体が1本につながる'), 's5b': ('⑤ 反対側も', '同じ位置から境を決める'), 's1': ('① 外側', '座骨端の下から飛節へ、丸く'), 's2': ('② 内側', '真ん中から飛節へ'),
       's3': ('③ アンダーライン', '目線をしっかり下げて'), 's4': ('④ 前肢', '足を持って、およそ45度'), 's5': ('⑤ 前胸の境', '耳と前肢を結んだ所'), 's6': ('⑥ 前胸 → アンダー', 'いちばん高く、下までつなぐ')}
def B(*p): return [(x*1.5, y*1.5) for x, y in bez(*p)]
def C(p0, p1, p2, p3, n=50):
    return [(((1-t)**3*p0[0]+3*(1-t)**2*t*p1[0]+3*(1-t)*t*t*p2[0]+t**3*p3[0])*1.5, ((1-t)**3*p0[1]+3*(1-t)**2*t*p1[1]+3*(1-t)*t*t*p2[1]+t**3*p3[1])*1.5) for t in [i/n for i in range(n+1)]]
def Lseg(a, b, n=10): return [((a[0]+(b[0]-a[0])*i/n)*1.5, (a[1]+(b[1]-a[1])*i/n)*1.5) for i in range(n+1)]
def line_only(big, pts, col=ORANGE, w=16):
    d = ImageDraw.Draw(big); d.line(pts, fill=WHITE, width=w+10, joint='curve'); d.line(pts, fill=col, width=w, joint='curve')
def pink_arrow(big, key, u):
    o = ARR[key]; d = ImageDraw.Draw(big); k = 1.5; w = 18
    def L(p): return [(x*k, y*k) for x, y in p]
    segs = []
    if 'lead' in o: segs.append(('line', np.linspace(o['lead'][0], o['lead'][1], 30)))
    segs.append(('arrow', np.array(o['arrow'])))
    lens = [float(np.hypot(*np.diff(p, axis=0).T).sum()) for _, p in segs]; tot = sum(lens); want = u*tot
    for (kind, p), ln in zip(segs, lens):
        if want <= 0: break
        cl = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; part = p[cl <= min(want, ln)]
        if len(part) < 2: break
        pts = L(part)
        sh = Image.new('RGBA', big.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).line(pts, fill=(0, 0, 0, 110), width=w+8, joint='curve')
        big.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4))); d = ImageDraw.Draw(big)
        d.line(pts, fill=PINK, width=w, joint='curve')
        r = w/2
        d.ellipse((pts[0][0]-r, pts[0][1]-r, pts[0][0]+r, pts[0][1]+r), fill=PINK)
        if kind == 'arrow' and want >= ln - 1:
            a = np.array(pts[-6]); b = np.array(pts[-1]); dv = (b-a)/np.linalg.norm(b-a); nv = np.array([-dv[1], dv[0]])
            tip = b + dv*34; tri = [tuple(tip), tuple(b - dv*14 + nv*30), tuple(b - dv*14 - nv*30)]
            d.polygon(tri, fill=PINK)
        want -= ln
def ov_for(name, no, text, kind):
    big = canvas(); d = ImageDraw.Draw(big)
    if kind == 'hook':
        # カット中心のいつもの題（12/14 と同じ形）を、画面のまん中あたりに
        cy = 600*1.5
        f0 = F(BK, 40); t0 = '✂ ハサミ'; w0 = tw(d, t0, f0)+110; x0 = (big.width-w0)//2; y0 = cy-300
        dark = (150, 28, 28)
        d.polygon([(x0-34, y0+14), (x0+6, y0+14), (x0+6, y0+84), (x0-34, y0+84), (x0-16, y0+49)], fill=dark)
        d.polygon([(x0+w0+34, y0+14), (x0+w0-6, y0+14), (x0+w0-6, y0+84), (x0+w0+34, y0+84), (x0+w0+16, y0+49)], fill=dark)
        d.rectangle((x0, y0, x0+w0, y0+74), fill=RED); d.text((x0+55, y0+10), t0, font=f0, fill=WHITE)
        f1 = F(BK, 58); t1 = 'ポメラニアンの'
        shadow_text(big, ((big.width-tw(d, t1, f1))//2, y0+110), t1, f1, WHITE)
        f2 = F(BK, 128); a, b = 'アンダー', 'ライン'; wa, wb = tw(d, a, f2), tw(d, b, f2); x = (big.width-wa-wb)//2
        shadow_text(big, (x, y0+190), a, f2, ORANGE, 12); shadow_text(big, (x+wa, y0+190), b, f2, WHITE, 12)
        f3 = F(BK, 44); t3 = '後肢から前胸まで、1本のラインに'
        shadow_text(big, ((big.width-tw(d, t3, f3))//2, y0+360), t3, f3, WHITE)
        return big
    if kind == 'still':
        stepbox(big, 'カット前', None); return big
    if name in BOX:
        # 12/17 11:16 藤原さん「参考動画の矢印の方向をしっかり分析して同じように」
        if name == 's1':   # 参考 19秒：外側を まっすぐ下へ → 下で内側（飛節）へ曲がる
            zakotsu(big, 390, 320, 'お尻の骨の出っぱり')
        elif name == 's2':  # 参考 33秒：真ん中から 飛節へ、右下に曲がる短い矢印
            zakotsu(big, 400, 310)
        elif name == 's3':  # 参考 49.5秒：後肢の前から 山なりに上がって、前（左）へ
            pass
        elif name == 's4':  # 参考 69秒：V字。上から足先（持っている所）へ下ろし、足先から右へ矢印＝およそ45度
            f = F(BK, 44); shadow_text(big, (230*1.5, 730*1.5), 'およそ45度', f, YEL)
        elif name == 's5':  # 参考 89秒：耳から前肢へ まっすぐ下（境）
            pass
        elif name == 's6':  # 参考 111秒：胸の上から下へ、お腹の下を回って 後ろへ（左右は動画に合わせて反転）
            pass
        stepbox(big, *BOX[name])
    return big

def point_still(name, src, t, kind):
    cap = f'seg/{name}_bg.png'
    run(f'ffmpeg -v error -y -ss {t} -i {V[src]} -frames:v 1 {cap}')
    bg = Image.open(cap).convert('RGBA').resize((int(W*S), int(H*S)), Image.LANCZOS)
    dark = Image.new('RGBA', bg.size, (0, 0, 0, 70)); bg.alpha_composite(dark)
    big = canvas(); d = ImageDraw.Draw(big)
    k = 1.5  # 720 の座標 → 1080
    if kind == 'arch':
        # 座骨端（左右）から飛節へ、外側のゆるやかなアーチ
        # 12/18 6:56 藤原さん「この部分は赤い矢印だけに」（スクショに書いた形）
        zakotsu(big, 455, 360)
        ARR['U'] = {'arrow': spline([(519, 458), (590, 560), (607, 690), (585, 752), (528, 792)], 14)}
        pink_arrow(big, 'U', 1.0)
        label(big, (360*k, 1010*k), 'ゆるやかなアーチ', F(BK, 46), bg=CREAM)
        label(big, (620*k, 905*k), '飛節', F(BK, 34), bg=CREAM)
    else:
        # 横：後肢の前から、お腹の下を通って、前胸へ（頭は左）
        P = bez((470*k, 720*k), (290*k, 760*k), (70*k, 650*k))
        dotted(d, P, w=14)
        label(big, (500*k, 770*k), '後肢', F(BK, 38), bg=CREAM); label(big, (95*k, 560*k), '前胸', F(BK, 38), bg=CREAM)
        label(big, (360*k, 900*k), '1本のラインでつなぐ', F(BK, 46))
    stepbox(big, 'ポイント', 'ゆるやかなアーチ' if kind == 'arch' else '後肢 → お腹 → 前胸を1本に')
    bg.alpha_composite(big)
    out = f'seg/{name}_still.png'; bg.convert('RGB').resize((W, H), Image.LANCZOS).save(out); return out

def end_panel():
    big = Image.new('RGB', (int(W*S), int(H*S)), CREAM); d = ImageDraw.Draw(big)
    f = F(BK, 40); t = '✂ ポメラニアンのアンダーライン'; w = tw(d, t, f)+110; x = (big.width-w)//2; y = 160
    d.rectangle((x, y, x+w, y+74), fill=RED); d.text((x+55, y+12), t, font=f, fill=WHITE)
    cw = (big.width-80-22)//2; ch = int(cw*1.3); y0 = 330
    for i, (src, tt, cx, cy, lb) in enumerate((('r2', 3.8, 330, 560, 'カット前'), ('r4', 165.9, 330, 560, '仕上がり'))):
        p = f'seg/end_{i}.png'; run(f'ffmpeg -v error -y -ss {tt} -i {V[src]} -frames:v 1 {p}')
        im = Image.open(p).convert('RGB'); cw0 = 540; ch0 = int(cw0*ch/cw)
        x0 = max(0, min(720-cw0, cx-cw0//2)); yy = max(0, min(1280-ch0, cy-ch0//2))
        im = im.crop((x0, yy, x0+cw0, yy+ch0)).resize((cw, ch), Image.LANCZOS)
        m = Image.new('L', (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, cw, ch), 24, fill=255)
        xx = 40+i*(cw+22); big.paste(im, (xx, y0), m)
        fl = F(BK, 38); lw = tw(d, lb, fl)+40
        d.rounded_rectangle((xx+(cw-lw)//2, y0-30, xx+(cw+lw)//2, y0+32), 30, fill=YEL if i else BROWN)
        d.text((xx+(cw-lw)//2+20, y0-26), lb, font=fl, fill=BROWN if i else WHITE)
    y = y0+ch+50
    d.rounded_rectangle((60, y, big.width-60, y+170), 28, fill=BROWN)
    f1 = F(BK, 50); t1 = '後肢 → お腹 → 前胸'; t2 = '1本のラインでつなぐ'
    d.text(((big.width-tw(d, t1, f1))//2, y+18), t1, font=f1, fill=WHITE); d.text(((big.width-tw(d, t2, f1))//2, y+90), t2, font=f1, fill=YEL)
    y += 220; fs = F(BD, 40); t = '保存して、次のカットで見返してね'; d.text(((big.width-tw(d, t, fs))//2, y), t, font=fs, fill=BROWN)
    y += 90; fb = F(BD, 32); t1 = 'フォローで次の回も届きます'; t2 = '@naohide_fujiwara'
    bw = max(tw(d, t1, fb), tw(d, t2, fb))+150; bx = (big.width-bw)//2
    d.rounded_rectangle((bx, y, bx+bw, y+120), 24, fill=WHITE); d.rounded_rectangle((bx+22, y+28, bx+86, y+92), 16, fill=(214, 41, 118))
    d.text((bx+108, y+14), t1, font=fb, fill=BROWN); d.text((bx+108, y+60), t2, font=F(BK, 30), fill=(214, 41, 118))
    p = 'seg/end_still.png'; big.resize((W, H), Image.LANCZOS).save(p); return p

lst = []; total = 0
for i, (name, src, a, b, sp, voice, no, text, kind) in enumerate(SC):
    vd = 0
    wav = f'seg/v{i}.wav'
    if voice:
        vt = voice
        for k2, v2 in VOICEFIX.items(): vt = vt.replace(k2, v2)
        vd = tts(vt, wav)
    seg = f'seg/{i:02d}_{name}.mkv'
    if kind == 'step':
        pre_s, posts = b; HOLD = 2.4; GROW = 0.7
        posts = [(src,)+tuple(c) if len(c) == 2 else tuple(c) for c in posts]
        npre = int(round(pre_s/sp*30)); nhold = int(round(HOLD*30)) if name in AKEY else 0
        pn = [int(round((c[2]-c[1])/sp*30)) for c in posts]
        if (npre+nhold+sum(pn))/30 < vd + 0.6: pn[-1] += int(round((vd+0.6)*30)) - npre - nhold - sum(pn)
        nf = npre + nhold + sum(pn); dur = nf/30
        cap = cv2.VideoCapture(V[src])
        bestv, still = -1, None
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(round((a-0.15)*30)))
        for _ in range(10):
            ok, f = cap.read()
            v = cv2.Laplacian(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), cv2.CV_64F).var()
            if v > bestv: bestv, still = v, f
        base_ov = ov_for(name, no, text, kind)
        small_ov = np.array(base_ov.resize((W, H), Image.LANCZOS))
        def comp(fr, ov):
            al = ov[..., 3:4].astype(np.uint16); rgb = ov[..., :3][..., ::-1].astype(np.uint16)
            return ((fr.astype(np.uint16)*(255-al) + rgb*al + 127)//255).astype(np.uint8)
        def frames(t0, n, vsrc=None):
            cp = cv2.VideoCapture(V[vsrc]) if vsrc else cap
            cp.set(cv2.CAP_PROP_POS_FRAMES, int(round(t0*30))); pos = 0; last = None; k = 0
            while k < n:
                want = int(round(k*sp))
                while pos <= want:
                    ok, f = cp.read(); pos += 1
                    if ok: last = f
                yield last; k += 1
        p = subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -i {wav} -filter_complex "[1:a]aresample=48000,aformat=channel_layouts=stereo,adelay=120|120,apad[a]" -map 0:v -map "[a]" -t {dur} -vf format=yuv444p -c:v libx264 -qp 0 -preset ultrafast -c:a pcm_s16le {seg}', shell=True, stdin=subprocess.PIPE)
        for f in frames(a-pre_s, npre): p.stdin.write(comp(f, small_ov).tobytes())
        cache = {}
        for fi in range(nhold):
            u = min(1.0, fi/(GROW*30)); key = round(u, 3)
            if key not in cache:
                im = base_ov.copy(); pink_arrow(im, AKEY[name], u)
                if name == 's6':
                    dd = ImageDraw.Draw(im); cx, cy = 607*1.5, 519*1.5
                    dd.ellipse((cx-20, cy-20, cx+20, cy+20), fill=RED, outline=WHITE, width=5)
                    label(im, (cx-150, cy-40), '胸骨端', F(BK, 40), bg=CREAM, fg=RED)
                cache[key] = np.array(im.resize((W, H), Image.LANCZOS))
            p.stdin.write(comp(still, cache[key]).tobytes())
        for c, n_ in zip(posts, pn):
            for f in frames(c[1], n_, c[0]): p.stdin.write(comp(f, small_ov).tobytes())
        p.stdin.close(); p.wait()
        lst.append(f"file '{os.path.basename(seg)}'"); total += dur; print(name, round(dur, 2), round(vd, 2), flush=True)
        continue
    if kind in ('still', 'arch', 'line', 'end'):
        if kind == 'still':
            img = f'seg/{name}_raw.png'; run(f'ffmpeg -v error -y -ss {a} -i {V[src]} -frames:v 1 {img}')
            bg = Image.open(img).convert('RGBA'); bg.alpha_composite(ov_for(name, no, text, kind).resize((W, H), Image.LANCZOS)); img = f'seg/{name}_still.png'; bg.convert('RGB').save(img)
            dur = max(1.2, vd + 0.5)
        elif kind == 'end':
            img = end_panel(); dur = max(6.0, vd+0.8)
        else:
            img = point_still(name, src, a, kind); dur = max(3.0, vd+0.7)
        vin = f'-loop 1 -t {dur} -i {img}'; vf = '[0:v]fps=30,format=yuv444p[v]'
    else:
        need = (b-a)/sp; dur = max(need, vd+0.6)
        b2 = a + dur*sp
        base_ov = ov_for(name, no, text, kind); nf0 = int(round(dur*30))
        odir = f'seg/ovf_{name}'; os.makedirs(odir, exist_ok=True)
        for fi in range(nf0):
            ts = a + fi/30*sp; im = base_ov.copy(); track_arrow(im, name, ts)
            im.resize((W, H), Image.LANCZOS).save(f'{odir}/{fi:04d}.png', compress_level=1)
        vin = f'-ss {a} -t {b2-a+0.2} -i {V[src]} -framerate 30 -i {odir}/%04d.png'
        vf = f'[0:v]setpts=(PTS-STARTPTS)/{sp},fps=30,format=rgba[b];[b][1:v]overlay=0:0:eof_action=repeat,format=yuv444p[v]'
    nf = int(round(dur*30)); dur = nf/30
    ain = f'-i {wav}' if voice else '-f lavfi -t 0.1 -i anullsrc=r=48000:cl=stereo'
    ai = 1 if kind in ('still', 'arch', 'line', 'end') else 2
    run(f'ffmpeg -v error -y {vin} {ain} -filter_complex "{vf};[{ai}:a]aresample=48000,aformat=channel_layouts=stereo,adelay=120|120,apad[a]" '
        f'-map "[v]" -map "[a]" -frames:v {nf} -t {dur} -c:v libx264 -qp 0 -preset ultrafast -c:a pcm_s16le {seg}')
    lst.append(f"file '{os.path.basename(seg)}'"); total += dur; print(name, round(dur, 2), round(vd, 2), flush=True)
open('seg/list.txt', 'w').write('\n'.join(lst))
run('ffmpeg -v error -y -f concat -safe 0 -i seg/list.txt -c:v libx264 -preset slow -crf 14 -profile:v high -level 4.2 -tune film -pix_fmt yuv420p '
    '-x264-params keyint=60:min-keyint=30 -c:a aac -b:a 192k -movflags +faststart out/reel.mp4')
print('total', round(total, 2))
