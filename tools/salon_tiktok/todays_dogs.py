# 今日のワンコたち（OLLIE MAGIC の TikTok）
# 11/20 藤原さん「毎日来たその日のワンコを動画にして切り替えながら紹介したい」
#   「飼い主さんが喜ぶ感じにして、季節的なものも取り入れて」「集客導線も成約につながる様に」
# 使い方: python3 todays_dogs.py <設定.json>
#   設定: {"out":..., "date":"11/20（金）", "season":"autumn", "photos":[...], "anniv": "18th Anniversary"}
import json, os, sys, subprocess, shutil
from playwright.sync_api import sync_playwright

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(sys.argv[1]))
OUT = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), 'out_' + os.path.splitext(os.path.basename(sys.argv[1]))[0])
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
TTS = os.path.join(HERE, 'tts_natural.py')
SEC = CFG.get('sec', 2.3)          # 1頭の長さ
XF = 0.35                          # 切りかえ（やさしく重ねる）

def run(c): subprocess.run(c, shell=True, check=True)
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).decode())

# 季節の飾り（右上・左下に葉っぱ／雪など。顔にかからない端だけ）
# 11/20 13:06 藤原さん「その日の美容オプションご利用のバージョンも、雰囲気変えて」→ style "spa"
STYLE = CFG.get('style', 'dogs')
SEASON = {
  'autumn': {'items': ['#c8642a', '#d98a3a', '#a8461f', '#e0b04a'], 'word': '秋のおめかし', 'shape': 'leaf'},
  'winter': {'items': ['#ffffff', '#e8f0f8', '#ffffff', '#dfe9f3'], 'word': '冬のおめかし', 'shape': 'snow'},
  'spring': {'items': ['#f6c1cf', '#f9d6de', '#f3a9bd', '#ffe3ea'], 'word': '春のおめかし', 'shape': 'petal'},
  'summer': {'items': ['#7cc6e8', '#a8dcf0', '#5bb3dd', '#ffe08a'], 'word': '夏のおめかし', 'shape': 'petal'},
}[CFG.get('season', 'autumn')] if STYLE != 'spa' else {'items': ['rgba(255,255,255,.85)', 'rgba(230,246,244,.85)', 'rgba(255,255,255,.7)', 'rgba(214,240,236,.8)'], 'word': '泡のスパタイム', 'shape': 'bubble'}
PAL = {'card': 'rgba(122,78,62,.86)', 'chip': 'rgba(122,78,62,.92)', 'k': '#f1e1d8', 'kfg': '#6b4334', 'bg': (251, 244, 238), 'shade': 'rgba(60,35,25,.55)'}
if STYLE == 'spa':
    PAL = {'card': 'rgba(78,128,126,.86)', 'chip': 'rgba(78,128,126,.92)', 'k': '#e3f3f0', 'kfg': '#2f5f5c', 'bg': (238, 247, 246), 'shade': 'rgba(30,70,70,.45)'}
# 11/20 17:55 藤原さん「次から今日ではなくこの日に変えた方が、その日に出なくても時系列的にいい」→「この日の」
TXT = {'title': CFG.get('titleText', 'この日の<br>ワンちゃんたち' if STYLE != 'spa' else 'この日の<br>美容オプション'),
       'chip': CFG.get('chipLabel', 'この日のワンちゃん' if STYLE != 'spa' else '泡のスパタイム'),
       'thanks': CFG.get('thanksText', '来てくれて<br>ありがとう' if STYLE != 'spa' else 'みんな<br>おつかれさま'),
       'sub': CFG.get('thanksSub', 'また、きれいにしにきてね' if STYLE != 'spa' else '泡でやさしく、うるおいケア')}

def leaf(x, y, s, r, c):
    if SEASON['shape'] == 'leaf':
        return (f"<svg style='position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg)' width='{s}' height='{s}' viewBox='0 0 100 100'>"
                f"<path d='M50 4 L58 30 L84 18 L72 44 L96 52 L70 60 L80 86 L54 72 L50 98 L46 72 L20 86 L30 60 L4 52 L28 44 L16 18 L42 30 Z' fill='{c}' opacity='.92'/>"
                f"<path d='M50 30 L50 98' stroke='rgba(90,40,10,.45)' stroke-width='3'/></svg>")
    if SEASON['shape'] == 'bubble':
        return (f"<svg style='position:absolute;left:{x}px;top:{y}px' width='{s}' height='{s}' viewBox='0 0 100 100'>"
                f"<circle cx='50' cy='50' r='44' fill='{c}' stroke='rgba(255,255,255,.95)' stroke-width='3'/>"
                f"<ellipse cx='36' cy='33' rx='12' ry='7' fill='rgba(255,255,255,.95)' transform='rotate(-35 36 33)'/></svg>")
    if SEASON['shape'] == 'snow':
        return (f"<svg style='position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg)' width='{s}' height='{s}' viewBox='0 0 100 100'>"
                f"<g stroke='{c}' stroke-width='7' stroke-linecap='round'><path d='M50 8V92M14 29L86 71M14 71L86 29'/></g></svg>")
    return (f"<svg style='position:absolute;left:{x}px;top:{y}px;transform:rotate({r}deg)' width='{s}' height='{s}' viewBox='0 0 100 100'>"
            f"<ellipse cx='50' cy='50' rx='26' ry='44' fill='{c}' opacity='.9'/></svg>")

def deco(corner_only=True):
    c = SEASON['items']
    out = ''
    # 右上
    for i, (x, y, s, r) in enumerate([(930, 150, 120, 20), (850, 250, 80, -30), (990, 300, 70, 60)]):
        out += leaf(x, y, s, r, c[i % 4])
    # 左下（TikTok の文字より上）
    for i, (x, y, s, r) in enumerate([(-20, 1380, 110, -15), (70, 1470, 76, 40), (10, 1290, 64, 75)]):
        out += leaf(x, y, s, r, c[(i + 1) % 4])
    return out

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;background:transparent;font-family:'Noto Serif CJK JP',serif;color:#fff;position:relative;overflow:hidden}
.top{position:absolute;left:0;right:0;top:0;height:330px;background:linear-gradient(PALSHADE,rgba(0,0,0,0))}
.hdr{position:absolute;left:60px;top:130px;display:flex;align-items:center;gap:18px;font-family:'Noto Sans CJK JP',sans-serif}
.chip{background:PALCHIP;color:#fff;border-radius:999px;padding:10px 26px;font-size:34px;font-weight:700}
.cnt{font-size:34px;font-weight:700;text-shadow:0 2px 8px rgba(0,0,0,.5)}
.ttlcard{position:absolute;left:70px;right:70px;top:1120px;background:PALCARD;border-radius:36px;padding:46px 40px 50px;text-align:center}
.ttlcard .k{display:inline-block;background:PALK;color:PALKFG;font-family:'Noto Sans CJK JP',sans-serif;font-weight:700;font-size:36px;border-radius:999px;padding:8px 28px}
.ttlcard .t{font-size:TTLSIZEpx;font-weight:700;margin-top:18px;line-height:1.2}
.ttlcard .s{font-size:40px;margin-top:16px;font-family:'Noto Sans CJK JP',sans-serif}
.thanks{position:absolute;left:70px;right:70px;top:1200px;background:PALCARD;border-radius:36px;padding:44px 40px;text-align:center}
.thanks .t{font-size:70px;font-weight:700;line-height:1.35}
.thanks .s{font-size:38px;margin-top:18px;font-family:'Noto Sans CJK JP',sans-serif;line-height:1.5}
"""
# 11/29 藤原さん「オーリー写真館 仕上げのマジックコレクションVol〇〇」→ 題の大きさ・札・ブランド行を設定で変えられる
CSS = CSS.replace("TTLSIZE", str(CFG.get('titleSize', 104)))
CSS = CSS.replace("PALCHIP", PAL["chip"]).replace("PALCARD", PAL["card"]).replace("PALKFG", PAL["kfg"]).replace("PALK", PAL["k"]).replace("PALSHADE", PAL["shade"])

photos = CFG['photos']; N = len(photos)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg = b.new_page(viewport={'width': W, 'height': H})
    def shot(html, path):
        pg.set_content(f"<html><head><style>{CSS}</style></head><body>{html}</body></html>"); pg.wait_for_timeout(120)
        pg.screenshot(path=path, omit_background=True)
    anniv = f"<div class='s'>{CFG['anniv']}</div>" if CFG.get('anniv') else ''
    # 11/30 藤原さん「日付は入れないで」: 日付の札は showDate:true のときだけ（PAPAの場所の札など）
    DATEHDR = f"<div class='hdr'><span class='chip'>{CFG['date']}</span></div>" if CFG.get('showDate') and CFG.get('date') else ''
    shot(f"<div class='top'></div>{deco()}{DATEHDR}"
         f"<div class='ttlcard'>{("<span class='k'>" + CFG.get('kLabel', SEASON['word']) + '</span>') if CFG.get('kLabel', SEASON['word']) else ''}<div class='t'>{TXT['title']}</div><div class='s'>{CFG.get('brandLine', 'Dog salon OLLIE MAGIC')}</div>{anniv}</div>", f'{OUT}/o_title.png')
    for i in range(N):
        shot(f"<div class='top'></div>{deco()}<div class='hdr'><span class='chip'>{TXT['chip']}</span><span class='cnt'>{i+1} / {N}</span></div>", f'{OUT}/o_{i}.png')
    shot(f"<div class='top'></div>{deco()}{DATEHDR}"
         f"<div class='thanks'><div class='t'>{TXT['thanks']}</div><div class='s'>{TXT['sub']}</div></div>", f'{OUT}/o_thanks.png')
    b.close()

def clip(src, ov, d, out, z0=1.0, z1=1.07):
    # 写真を縦 1920 に合わせて中央で切り取り（縮めすぎない）、ゆっくり寄る。上に飾りの画像を重ねる。途中は劣化なし。
    n = int(round(d * FPS))
    vf = (f"scale=-2:3840,crop=2160:3840,zoompan=z='{z0}+({z1}-{z0})*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS},format=yuv444p")
    run(f"ffmpeg -v error -y -loop 1 -i '{src}' -i '{ov}' -filter_complex \"[0:v]{vf}[b];[b][1:v]overlay=0:0,format=yuv444p\" -t {d} -r {FPS} -c:v libx264 -qp 0 -preset ultrafast {out}")

# 声（最初と最後だけ。途中は写真をゆっくり見てもらう）
v1, v2 = f'{OUT}/v_title.wav', f'{OUT}/v_end.wav'
run(f'python3 {TTS} "{CFG.get("voiceTitle","この日、オーリーマジックに来てくれた、ワンちゃんたちです。" if STYLE != "spa" else "この日、美容オプションを、してくれた、ワンちゃんたちです。")}" {v1} >/dev/null 2>&1')
run(f'python3 {TTS} "{CFG.get("voiceThanks","来てくれて、ありがとう。" if STYLE != "spa" else "みんな、おつかれさま。")}" {OUT}/v_thanks.wav >/dev/null 2>&1')
run(f'python3 {TTS} "{CFG.get("voiceEnd","ご予約は、プロフィールのラインから、どうぞ。")}" {v2} >/dev/null 2>&1')
# 11/20 10:53 藤原さん「犬の紹介中を話し続けることは出来ます？お店の特長でもお店に関してであればなんでも、その都度変わってもいい」
# → ワンコの紹介のあいだ、お店のことを話し続ける（talk の文。毎回ちがう話にする）。長ければ1頭の秒数をのばす。
talk = CFG.get('talk', [])
vt = f'{OUT}/v_talk.wav'; tL = 0.0
if talk:
    seg = []
    for j, line in enumerate(talk):
        w = f'{OUT}/v_talk_{j}.wav'
        run(f'python3 {TTS} "{line}" {w} >/dev/null 2>&1'); seg.append(w)
    run(f"ffmpeg -v error -y -f lavfi -t 0.35 -i anullsrc=r=24000:cl=mono {OUT}/gap.wav")
    lst = open(f'{OUT}/talk.txt', 'w')
    for j, w in enumerate(seg):
        lst.write(f"file '{w}'\n")
        if j < len(seg) - 1: lst.write(f"file '{OUT}/gap.wav'\n")
    lst.close()
    run(f"ffmpeg -v error -y -f concat -safe 0 -i {OUT}/talk.txt -ar 24000 -ac 1 {vt}")
    tL = dur(vt)
    need = (tL + 0.9) / N + XF
    if need > SEC:
        SEC = min(3.4, round(need, 2))
    print('talk', round(tL, 2), 'sec per dog', SEC)
else:
    run(f"ffmpeg -v error -y -f lavfi -t 0.1 -i anullsrc=r=24000:cl=mono {vt}")
dT = max(3.2, 0.3 + dur(v1) + 0.6); dK = max(2.8, 0.3 + dur(f'{OUT}/v_thanks.wav') + 0.6); dE = max(4.0, 0.3 + dur(v2) + 0.7)

parts = []
# 題の背景：今日の子を全員並べた写真（同じ子が2回続かないように）
from PIL import Image, ImageOps
# 11/29：題の札で下の段の子がかくれないように、全員を札より上（縦 250〜1110px）に並べる
cols = 3 if N <= 6 else (4 if N <= 12 else 5); rows = (N + cols - 1) // cols
GY0, GH = 500, 1720
cw, ch = 2160 // cols, GH // rows
col = Image.new('RGB', (2160, 3840), PAL['bg'])
for i, f in enumerate(photos):
    im = ImageOps.fit(Image.open(f).convert('RGB'), (cw - 12, ch - 12), Image.LANCZOS, centering=(0.5, 0.4))
    r, c = divmod(i, cols)
    cnt = cols if r < rows - 1 else N - cols * (rows - 1)          # 11/20 11:58 藤原さん：下の列が足りないときは真ん中によせる
    xo = (cols - cnt) * cw // 2
    col.paste(im, (xo + c * cw + 6, GY0 + r * ch + 6))
if N % cols:
    # あまった枠はロゴの色の地に店名
    pass
col.save(f'{OUT}/collage.jpg', quality=97, subsampling=0)
clip(f'{OUT}/collage.jpg', f'{OUT}/o_title.png', dT, f'{OUT}/c_title.mp4', 1.0, 1.04); parts.append((f'{OUT}/c_title.mp4', dT))
for i, ph in enumerate(photos):
    clip(ph, f'{OUT}/o_{i}.png', SEC, f'{OUT}/c_{i}.mp4', *((1.08, 1.0) if STYLE == 'spa' else (1.0, 1.07))); parts.append((f'{OUT}/c_{i}.mp4', SEC))
# 11/20 10:42 藤原さん「最後特定の一匹を出すと、何でうちの子出さないんだとなりそう。みんなが映るように、ちょっと演出を加えて」
# → ありがとうの場面は、その日の子が1頭ずつ「ぽん」と並んでいく（全員が同じ大きさ）。最後の画面も全員の並び。
from PIL import ImageDraw
def tiles_layout(n, x0, y0, w, h, gap):
    cols = 3 if n <= 9 else 4
    rows = (n + cols - 1) // cols
    tw = (w - gap * (cols - 1)) / cols; th = (h - gap * (rows - 1)) / rows
    out = []
    for i in range(n):
        r, c = divmod(i, cols)
        cnt = cols if r < rows - 1 else n - cols * (rows - 1)      # 最後の段は真ん中によせる
        xs = x0 + (w - (cnt * tw + (cnt - 1) * gap)) / 2
        out.append((xs + c * (tw + gap), y0 + r * (th + gap), tw, th))
    return out
def tile_img(f, tw, th, rad, border=8):
    im = ImageOps.fit(Image.open(f).convert('RGB'), (int(tw) - 2 * border, int(th) - 2 * border), Image.LANCZOS, centering=(0.5, 0.38))
    t = Image.new('RGBA', (int(tw), int(th)), (255, 255, 255, 0))
    m = Image.new('L', t.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, t.size[0] - 1, t.size[1] - 1], rad, fill=255)
    bg = Image.new('RGBA', t.size, (255, 255, 255, 255)); t.paste(bg, (0, 0), m)
    m2 = Image.new('L', im.size, 0); ImageDraw.Draw(m2).rounded_rectangle([0, 0, im.size[0] - 1, im.size[1] - 1], max(4, rad - border), fill=255)
    t.paste(im, (border, border), m2)
    return t
lay = tiles_layout(N, 40, 300, 1000, 860, 16)
tiles = [tile_img(f, tw, th, 26) for f, (x, y, tw, th) in zip(photos, lay)]
STEP, POP = 0.12, 0.32
dK = max(dK, 0.2 + STEP * N + POP + 1.3)
ovl = Image.open(f'{OUT}/o_thanks.png').convert('RGBA')
nF = int(round(dK * FPS))
pr = subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -qp 0 -preset ultrafast -pix_fmt yuv444p {OUT}/c_thanks.mp4", shell=True, stdin=subprocess.PIPE)
for fi in range(nF):
    t = fi / FPS
    fr = Image.new('RGBA', (W, H), PAL['bg'] + (255,))
    for i, ((x, y, tw, th), tl) in enumerate(zip(lay, tiles)):
        k = (t - 0.2 - i * STEP) / POP
        if k <= 0: continue
        k = min(1.0, k); e = 1 - (1 - k) ** 3                       # やわらかく止まる
        sc = 0.55 + 0.45 * e + 0.06 * __import__('math').sin(__import__('math').pi * min(1, k * 1.0)) * (1 - e)  # ほんの少し弾む
        w2, h2 = max(2, int(tw * sc)), max(2, int(th * sc))
        im = tl.resize((w2, h2), Image.BILINEAR)
        if e < 1:
            a = im.split()[3].point(lambda v: int(v * e)); im.putalpha(a)
        fr.alpha_composite(im, (int(x + (tw - w2) / 2), int(y + (th - h2) / 2)))
    fr.alpha_composite(ovl)
    pr.stdin.write(fr.convert('RGB').tobytes())
pr.stdin.close(); pr.wait()
parts.append((f'{OUT}/c_thanks.mp4', dK))

# 最後の画面：end_ollie.jpg の枠（597×597）に、その日の子みんなを並べる（1頭だけにしない）
end = Image.open(os.path.join(HERE, CFG.get('endImage', 'end_ollie.jpg'))).convert('RGBA')
box = Image.new('RGBA', (597, 597), (255, 255, 255, 255))
for f, (x, y, tw, th) in zip(photos, tiles_layout(N, 6, 6, 585, 585, 6)):
    box.alpha_composite(tile_img(f, tw, th, 12, border=3), (int(x), int(y)))
end.alpha_composite(box, tuple(CFG.get('endBox', (242, 511)))); end = end.convert('RGB')
end.save(f'{OUT}/end.png')
run(f"ffmpeg -v error -y -loop 1 -i {OUT}/end.png -vf format=yuv444p -t {dE} -r {FPS} -c:v libx264 -qp 0 -preset ultrafast {OUT}/c_end.mp4")
parts.append((f'{OUT}/c_end.mp4', dE))

# つなぐ（やさしく重ねる切りかえ）
inp = ' '.join(f'-i {p}' for p, _ in parts)
fc = ''; prev = '[0:v]'; off = 0.0
for k in range(1, len(parts)):
    off += parts[k-1][1] - XF
    fc += f"{prev}[{k}:v]xfade=transition={'fadewhite' if STYLE == 'spa' else 'fade'}:duration={XF}:offset={off:.3f}[x{k}];"; prev = f'[x{k}]'
total = sum(d for _, d in parts) - XF * (len(parts) - 1)
# 声の位置
tEnd = total - dE + 0.3; tThanks = total - dE - dK + XF + 0.3; tTalk = dT - XF + 0.45
fc += f"{prev}format=yuv420p[v];[{len(parts)}:a]adelay=300|300[a1];[{len(parts)+1}:a]adelay={int(tThanks*1000)}|{int(tThanks*1000)}[a2];[{len(parts)+2}:a]adelay={int(tEnd*1000)}|{int(tEnd*1000)}[a3];[{len(parts)+3}:a]adelay={int(tTalk*1000)}|{int(tTalk*1000)}[a4];[a1][a2][a3][a4]amix=inputs=4:normalize=0,apad[a]"
run(f"ffmpeg -v error -y {inp} -i {v1} -i {OUT}/v_thanks.wav -i {v2} -i {vt} -filter_complex \"{fc}\" -map [v] -map [a] -t {total:.3f} "
    f"-c:v libx264 -crf 16 -preset slow -profile:v high -pix_fmt yuv420p -r {FPS} -c:a aac -b:a 192k -movflags +faststart {CFG['out']}")
print('done', CFG['out'], round(total, 2), os.path.getsize(CFG['out']))
