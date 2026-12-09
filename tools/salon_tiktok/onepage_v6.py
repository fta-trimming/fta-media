# 生産性の日曜「1枚リール v6」（題→カード4枚が1つずつ→答えは…？→💥答えの箱）。12/13 の v6 の見た目に合わせて作り直した道具。
# 使い方: python3 onepage_v6.py <設定.json>
#  設定: out, hook{file,start,sec}, title(html), cards[[ラベル, 1行目, 2行目(強調)],...4つ], answer{head, lines(html), chips[], note}, save, music
# 曲は SUMMER TRIANGLE（しゃろう・OpenTracks・サイト準拠）。曲は GitHub に置かない。声なし。
import json, os, sys, subprocess, shutil
from playwright.sync_api import sync_playwright
CFG = json.load(open(sys.argv[1])); W, H, FPS = 1080, 1920, 30
OUT = CFG['out']; TMP = OUT + '_frames'; shutil.rmtree(TMP, ignore_errors=True); os.makedirs(TMP)
HOOK = CFG['hook']['sec']; T = CFG.get('total', 18.5)
TT = {'title': HOOK, 'cards': [HOOK + 1.2 + i * 1.7 for i in range(4)], 'q': HOOK + 1.2 + 4 * 1.7 + 0.3}
TT['ans'] = TT['q'] + 1.6; TT['save'] = TT['ans'] + 1.5
paw = "<svg xmlns='http://www.w3.org/2000/svg' width='180' height='180'><g fill='%23cfe0d3'><ellipse cx='60' cy='70' rx='14' ry='12'/><ellipse cx='44' cy='52' rx='5' ry='7'/><ellipse cx='56' cy='46' rx='5' ry='7'/><ellipse cx='68' cy='46' rx='5' ry='7'/><ellipse cx='78' cy='54' rx='5' ry='7'/><ellipse cx='150' cy='150' rx='14' ry='12'/><ellipse cx='134' cy='132' rx='5' ry='7'/><ellipse cx='146' cy='126' rx='5' ry='7'/><ellipse cx='158' cy='126' rx='5' ry='7'/><ellipse cx='168' cy='134' rx='5' ry='7'/></g></svg>"
cards = "".join(f"<div class='cd{' hint' if i == 3 else ''}' id='c{i}'><span class='lab'>{c[0]}</span><span class='no'>{i+1}</span><div class='tx'>{c[1]}<br><b>{c[2]}</b></div></div>" for i, c in enumerate(CFG['cards']))
A = CFG['answer']
chips = "".join(f"<span class='chip'>{c}</span>" for c in A['chips'])
html = f"""<!doctype html><html><head><meta charset='utf-8'><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;overflow:hidden;background:#e7f0e9 url("data:image/svg+xml;utf8,{paw}");font-family:'Noto Sans CJK JP',sans-serif;position:relative}}
.brand{{position:absolute;top:84px;left:0;right:0;text-align:center;font-size:24px;font-weight:700;letter-spacing:3px;color:#24402f}}
.hd{{position:absolute;top:128px;left:36px;right:36px;background:#24402f;border-radius:18px;padding:34px 20px;text-align:center;font-family:'Noto Serif CJK JP',serif;font-weight:900;color:#fff;font-size:66px;line-height:1.3}}
.hd em{{font-style:normal;color:#f6d77a}}
.list{{position:absolute;top:500px;left:40px;right:40px}}
.cd{{position:relative;background:#fff;border:4px solid #24402f;border-radius:16px;padding:44px 30px 44px 130px;margin-bottom:50px;opacity:0;transform:translateY(30px)}}
.cd.hint{{background:#fff4dc;border-color:#d08a1a}}
.lab{{position:absolute;top:-22px;left:90px;background:#24402f;color:#fff;font-size:22px;font-weight:700;padding:3px 14px;border-radius:20px}}
.hint .lab{{background:#d08a1a}}
.no{{position:absolute;left:28px;top:50%;margin-top:-38px;width:76px;height:76px;border-radius:50%;background:#f6d77a;color:#24402f;font-size:40px;font-weight:900;text-align:center;line-height:76px}}
.tx{{font-size:50px;font-weight:700;color:#24402f;line-height:1.4}} .tx b{{color:#c8700a}}
.q{{position:absolute;top:1690px;left:0;right:0;text-align:center;font-family:'Noto Serif CJK JP',serif;font-weight:900;font-size:66px;color:#24402f;opacity:0}}
.foot{{position:absolute;bottom:42px;left:0;right:0;text-align:center;font-size:24px;font-weight:700;color:#3d6b4f}}
.rays{{position:absolute;inset:0;opacity:0;background:repeating-conic-gradient(from 0deg at 50% 46%,#f6d77a 0deg 9deg,#e7f0e9 9deg 22deg)}}
.ans{{position:absolute;top:560px;left:36px;right:36px;background:#fff;border:6px solid #24402f;border-radius:22px;padding:90px 36px 40px;text-align:center;opacity:0}}
.boom{{position:absolute;top:-96px;left:50%;margin-left:-90px;font-size:150px;line-height:1}}
.ans .k{{font-size:36px;font-weight:700;color:#3d6b4f}}
.ans .big{{font-family:'Noto Serif CJK JP',serif;font-weight:900;font-size:78px;color:#24402f;line-height:1.5;margin-top:14px}}
.ans .big .y{{background:linear-gradient(transparent 62%,#f6d77a 62%)}}
.ans .ln{{border-top:3px dashed #cfd8d2;margin:30px 0 26px}}
.chip{{display:inline-block;background:#eef3ef;border-radius:12px;padding:10px 20px;margin:8px;font-size:40px;font-weight:700;color:#24402f}}
.ans .nt{{margin-top:26px;font-size:40px;color:#444;line-height:1.6}}
.save{{position:absolute;top:1660px;left:0;right:0;text-align:center;font-size:46px;font-weight:900;color:#24402f;opacity:0}}
</style></head><body>
<div class='rays' id='rays'></div>
<div class='brand'>FUJIWARA TRIMMING ACADEMY</div>
<div class='hd' id='hd'>{CFG['title']}</div>
<div class='list' id='list'>{cards}</div>
<div class='q' id='q'>答えは…？</div>
<div class='ans' id='ans'><div class='boom'>💥</div><div class='k'>明日やること</div><div class='big'>{A['big']}</div><div class='ln'></div>{chips}<div class='nt'>{A['note']}</div></div>
<div class='save' id='save'>{CFG['save']}</div>
<div class='foot'>@fujiwara__trimming</div>
<script>
const TT={json.dumps(TT)};
function cl(x){{return Math.max(0,Math.min(1,x))}}
function setT(t){{
 for(let i=0;i<4;i++){{const e=document.getElementById('c'+i);const p=cl((t-TT.cards[i])/0.3);e.style.opacity=p;e.style.transform='translateY('+(30*(1-p))+'px)';}}
 document.getElementById('q').style.opacity=cl((t-TT.q)/0.3)*(t<TT.ans?1:0);
 const a=t>=TT.ans; document.getElementById('list').style.opacity=a?0:1;
 document.getElementById('hd').style.opacity=a?0:1;
 const pa=cl((t-TT.ans)/0.25); const ans=document.getElementById('ans'); ans.style.opacity=pa;
 const sh=(t-TT.ans<0.5&&a)?Math.sin((t-TT.ans)*60)*10*(1-(t-TT.ans)/0.5):0;
 ans.style.transform='scale('+(0.7+0.3*pa)+') translateX('+sh+'px)';
 const r=document.getElementById('rays'); r.style.opacity=a?0.85:0; r.style.transform='rotate('+((t-TT.ans)*6)+'deg) scale(1.6)';
 document.getElementById('save').style.opacity=cl((t-TT.save)/0.3);
}}
</script></body></html>"""
hp = os.path.join(TMP, 'p.html'); open(hp, 'w').write(html)
N = int(round((T - HOOK) * FPS))
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': W, 'height': H})
    pg.goto('file://' + hp); pg.wait_for_timeout(600)
    for i in range(N):
        pg.evaluate(f'setT({HOOK + i / FPS})'); pg.screenshot(path=f'{TMP}/f{i:05d}.png')
    b.close()
h = CFG['hook']
def run(c): subprocess.run(c, shell=True, check=True)
run(f"ffmpeg -v error -y -ss {h['start']} -t {HOOK} -i \"{h['file']}\" -an -vf \"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},fps={FPS},format=yuv420p\" -c:v libx264 -qp 0 -preset ultrafast {TMP}/hook.mp4")
run(f"ffmpeg -v error -y -framerate {FPS} -i {TMP}/f%05d.png -vf format=yuv420p -c:v libx264 -qp 0 -preset ultrafast {TMP}/cards.mp4")
open(f'{TMP}/l.txt', 'w').write("file 'hook.mp4'\nfile 'cards.mp4'\n")
run(f"ffmpeg -v error -y -f concat -safe 0 -i {TMP}/l.txt -c copy {TMP}/v.mp4")
run(f"ffmpeg -v error -y -i {TMP}/v.mp4 -i \"{CFG['music']}\" -map 0:v -map 1:a -t {T} -af \"loudnorm=I=-15,afade=t=out:st={T-1.5}:d=1.5\" -c:v libx264 -crf 16 -preset slow -tune animation -profile:v high -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart {OUT}")
run(f"ffmpeg -v error -y -ss {TT['ans']+1.0} -i {OUT} -frames:v 1 -q:v 2 {OUT[:-4]}_cover.jpg")
shutil.rmtree(TMP); print('done', OUT, os.path.getsize(OUT))
