# 木曜のThreads「今週のふり返り」画像（リール本番の最後のコマの仕上がり写真を使う）
import base64,io,subprocess,sys
from PIL import Image
from playwright.sync_api import sync_playwright
def fr(f,t):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',f,'-frames:v','1','-f','image2pipe','-c:v','png','-'],capture_output=True,check=True).stdout
    return Image.open(io.BytesIO(b)).convert('RGB')
def uri(im):
    o=io.BytesIO(); im.save(o,'PNG'); return 'data:image/png;base64,'+base64.b64encode(o.getvalue()).decode()
a=fr('cut/2026-12-14/reel_v3.mp4',101); b=fr('cut/2026-12-16/reel_v3.mp4',44)
P=[uri(a.crop((370,275,690,720))),uri(b.crop((30,375,350,820))),uri(b.crop((370,375,690,820)))]
L=[('月','全身バリカン','仕上がり'),('水','足回り','バリカン主体'),('水','足回り','ハサミだけ')]
cards=''.join(f'<div class=c><img src="{p}"><div class=l><b>{d}</b>{t}</div><div class=s>{s}</div></div>' for p,(d,t,s) in zip(P,L))
pts=[('ボディは、頭から放射状の毛流に沿って','刃は5mm'),('脇の筋・タックアップに、刃を入れない','脇の筋は、筋と逆の方向に向きを変える'),('足回りは、ハサミが苦手ならバリカン主体','甲は3mmのバリカンで刈る')]
ps=''.join(f'<div class=p><i>{n}</i><div><b>{x}</b><span>{y}</span></div></div>' for n,(x,y) in enumerate(pts,1))
h=f'''<meta charset=utf8><style>*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1350px;background:#231a17;color:#fff;font-family:"Noto Sans CJK JP";padding:56px 40px}}
.k{{color:#f6d77a;font-size:34px;font-weight:700;text-align:center}}h1{{font-size:66px;font-weight:900;text-align:center;margin:4px 0 34px}}
.r{{display:flex;gap:20px}}.c{{flex:1;text-align:center}}.c img{{width:320px;height:445px;border-radius:18px;display:block}}
.l{{font-size:32px;font-weight:700;margin-top:14px}}.l b{{background:#f6d77a;color:#231a17;border-radius:8px;padding:0 9px;margin-right:9px}}.s{{font-size:28px;color:#f3ede3}}
.p{{display:flex;gap:22px;align-items:center;background:#f3ede3;color:#231a17;border-radius:18px;padding:13px 24px;margin-top:16px}}.p i{{font-style:normal;background:#231a17;color:#f6d77a;width:58px;height:58px;line-height:58px;border-radius:50%;text-align:center;font-size:34px;font-weight:900;flex:none}}.p b{{display:block;font-size:40px;line-height:1.3}}.p span{{font-size:28px}}
.f{{text-align:center;font-size:32px;font-weight:700;color:#f6d77a;margin-top:24px}}</style>
<div class=k>今週のカットのふり返り</div><h1>チワワ、バリカンの3つの要点</h1><div class=r>{cards}</div><div style="height:14px"></div>{ps}<div class=f>保存して、次のカットの前に見返してね</div>'''
with sync_playwright() as p:
    br=p.chromium.launch(); g=br.new_page(viewport=dict(width=1080,height=1350),device_scale_factor=2); g.set_content(h); g.wait_for_timeout(500)
    print(g.evaluate('[document.documentElement.scrollHeight,document.querySelector(".f").getBoundingClientRect().bottom]'))
    im=Image.open(io.BytesIO(g.screenshot())).convert('RGB'); im.save('cut/2026-12-17/threads_furikaeri.jpg',quality=95,subsampling=0); im.resize((540,675)).save(sys.argv[1])
