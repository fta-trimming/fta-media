import os
from playwright.sync_api import sync_playwright
D='file://'+os.getcwd()+'/'
K='#231a17';Y='#f6d77a';C='#f3ede3'
B=f'<meta charset=utf-8><style>*{{margin:0;padding:0;box-sizing:border-box}}body{{font-family:"Noto Sans CJK JP";font-weight:700;color:{K};position:relative;overflow:hidden}}.im{{background-size:cover;background-repeat:no-repeat}}b{{font-weight:900}}</style>'
# (番号,題,ひとこと,コマ,縦位置%,説明3行)
ST=[('①','後肢（こうし）','クリッパーラインを なじませる','g_1_7.2.jpg',45,['クリッパーライン','を なじませる','','使うハサミ：','セニング']),
('②','後肢の前側','足先に向かって 適度な太さに','g_1_38.jpg',88,['タックアップの','位置から','つながるように','','足先に向かって','適度な太さに']),
('③','飛節（ひせつ）の下','45度で 切り上がるように','g_1_61.2.jpg',88,['飛節の下は','45度で','切り上がるように','カット']),
('④','後肢の内側','外側と 同じ太さに','g_1_76.4.jpg',85,['骨格を軸にして','外側と同じ太さに','なるようにカット']),
('⑤','アンダーライン','緑＝タックアップ　黄色＝肘','g_1_114.6.jpg',35,['タックアップと','肘をつなげる','','クリッパーライン','と平行にカット']),
('⑥','前肢（ぜんし）','アンダーラインと まっすぐ','g_2_3.2.jpg',40,['足を持って','アンダーラインと','まっすぐつながる','ように カット','','そのあと','全体をそろえる']),
('⑦','しっぽ','フチを整える','g_2_98.jpg',22,['しっぽの','フチを整える']),
('⑧','胸','まん中が いちばん高く','g_2_137.2.jpg',68,['10mm で','クリッピング','','クリッパーライン','の盛り上がりを','刈って まん中を','いちばん高く']),
('⑨','眉とひげ','眉は 目が見えるくらいに','g_3_42.jpg',22,['眉は','目が見えるくらい','','ひげは','シュナウザー','らしく残す'])]
J=[] # (名,w,h,scale,html)
for i,(n,t,h,f,y,_) in enumerate(ST,1):
  J.append((f'note_1228_{i:02d}.jpg',1080,1200,1,f'<div class="im" style="width:1080px;height:1200px;background-image:url({D}{f});background-position:50% {y}%"><div style="position:absolute;left:24px;top:24px;background:{K};color:{Y};font-size:52px;font-weight:900;padding:10px 30px;border-radius:16px">{n} {t}</div><div style="position:absolute;bottom:34px;width:100%;text-align:center"><span style="display:inline-block;background:{C};border:4px solid {K};border-radius:40px;font-size:44px;font-weight:900;padding:8px 36px">{h}</span></div></div>'))
def ba(w,h,fs,gap):
  c=lambda f,y,l,k:f'<div class="im" style="width:{w}px;height:{h}px;border-radius:20px;background-image:url({D}{f});background-position:50% {y}%;position:relative;overflow:hidden"><span style="position:absolute;left:0;top:0;border-radius:0 0 20px 0;padding:{fs//4}px {fs//2}px;font-size:{fs}px;font-weight:900;background:{Y if k else K};color:{K if k else "#fff"}">{l}</span></div>'
  return f'<div style="display:flex;gap:{gap}px;justify-content:center">'+c('st_1_4.3.jpg',72,'後肢 バリカンだけ',0)+c('st_1_66.jpg',72,'後肢 仕上げ後',1)+c('st_2_122.2.jpg',78,'胸 バリカンだけ',0)+c('st_2_150.2.jpg',78,'胸 仕上げ後',1)+'</div>'
J.append(('note_1228_10.jpg',2340,1000,1,f'<div style="width:2340px;height:1000px;background:{C};padding-top:40px">{ba(550,920,46,24)}</div>'))
J.append(('note_1228_00.jpg',1280,670,2,f'''<div style="width:1280px;height:670px;background:{K};color:#fff"><div style="position:absolute;left:70px;top:150px"><span style="background:{Y};color:{K};font-size:32px;font-weight:900;padding:6px 22px;border-radius:8px">ハサミ・仕上げ</span><div style="font-size:52px;font-weight:900;margin-top:34px">シュナウザーの</div><div style="font-size:88px;font-weight:900;color:{Y};line-height:1.25">仕上げカット</div><div style="font-size:36px;margin-top:14px">ラインを つなげる 9つの手順</div></div>
<div style="position:absolute;right:44px;top:104px;display:flex;gap:18px">'''+''.join(f'<div style="text-align:center"><span style="font-size:26px;font-weight:900;padding:3px 20px;border-radius:20px;background:{b};color:{K}">{l}</span><div class="im" style="margin-top:10px;width:270px;height:420px;border-radius:14px;background-image:url({D}{f});background-position:50% {y}%"></div></div>' for f,y,l,b in [('st_1_4.3.jpg',90,'BEFORE',C),('st_1_66.jpg',90,'AFTER',Y)])+'</div></div>'))
# 刈り方シート
def cell(s,w,h,ih):
  n,t,_,f,y,tx=s
  return f'<div style="width:{w}px;height:{h}px;background:#fff;border:3px solid {K};border-radius:16px;padding:12px"><div style="background:{K};color:{Y};font-size:30px;font-weight:900;border-radius:10px;padding:5px 16px">{n} {t}</div><div style="display:flex;gap:16px;margin-top:10px"><div class="im" style="flex:none;width:244px;height:406px;border-radius:8px;background-image:url({D}{f});background-position:50% 60%"></div><div style="font-size:25px;line-height:1.7;padding-top:14px">{"<br>".join(tx)}</div></div></div>'
def page(p,body): return f'<div style="width:1240px;height:1754px;background:{C};position:relative;page-break-after:always;overflow:hidden"><div style="background:{K};height:158px;padding:26px 60px"><div style="font-size:54px;color:{Y};font-weight:900;line-height:1.2">シュナウザーの仕上げカット 刈り方シート</div><div style="font-size:24px;color:{C};margin-top:8px">バリカンのあと、ラインをつなげる 9つの手順　　藤原とりみんぐ堂 @naohide_fujiwara　{p}/2</div></div>{body}</div>'
g='display:grid;grid-template-columns:repeat(2,548px);gap:18px;justify-content:center;margin-top:22px'
leg=f'''<div style="background:{K};color:{C};border-radius:16px;padding:26px 32px"><div style="font-size:36px;color:{Y};font-weight:900">言葉と矢印の見方</div><div style="font-size:25px;line-height:1.75;margin-top:10px"><b style="color:#4fd34f">緑の矢印</b>　タックアップ（お腹が後肢に<br>　向かって上がる所）<br><b style="color:#ffd21f">黄色の矢印</b>　肘（ひじ）<br><b style="color:#ff4f86">赤の矢印</b>　カットするライン<br><b style="color:{Y}">クリッパーライン</b>　バリカンで刈った所と<br>　残した毛の さかい目<br><b style="color:{Y}">飛節</b>　後肢の かかとの関節</div></div>'''
p1=page(1,f'<div style="{g}">'+''.join(cell(s,548,498,300) for s in ST[:5])+leg+'</div>')
p2=page(2,f'<div style="{g}">'+''.join(cell(s,548,498,300) for s in ST[5:])+f'</div><div style="width:1114px;margin:18px auto 0;background:#fff;border:3px solid {K};border-radius:16px;padding:12px"><div style="background:{K};color:{Y};font-size:30px;font-weight:900;border-radius:10px;padding:5px 16px;margin-bottom:10px">仕上げる前 → 仕上げた後</div>{ba(262,370,22,10)}</div><div style="text-align:center;font-size:23px;margin-top:10px">眉とひげは一例です。オーダーに合わせてカットしてください。</div>')
# 20:00 ストーリーズ
T='text-shadow:0 0 14px #000,0 4px 10px #000,0 0 40px #000a'
J.append(('story.jpg',1080,1920,2,f'<div class="im" style="width:1080px;height:1920px;background-image:url({D}face.png)"><div style="position:absolute;top:930px;width:100%;text-align:center;color:#fff;{T}"><div style="font-size:74px;font-weight:900">シュナウザーの</div><div style="font-size:128px;font-weight:900;line-height:1.15"><span style="color:{Y}">仕上げ</span>カット</div><div style="font-size:54px;font-weight:900;margin-top:8px">ラインを つなげる 9つの手順</div></div><div style="position:absolute;left:60px;right:60px;top:1350px;background:{Y};border-radius:36px;text-align:center;padding:26px 0"><div style="font-size:60px;font-weight:900">リールに「仕上げ」とコメント</div><div style="font-size:44px;line-height:1.5;margin-top:6px">仕上げカットの刈り方シートを<br>DMでプレゼント中</div></div></div>'))
# 夜の5枚
def arc(n,lab,body,nx):
  bars=''.join(f'<i style="flex:1;height:8px;border-radius:4px;background:{Y if i<n else "#6b5a52"}"></i>' for i in range(5))
  return f'<div style="width:1080px;height:1920px;background:#2a1b14;color:#fff;padding:210px 90px 0"><div style="display:flex;gap:14px">{bars}</div><div style="display:inline-block;background:{Y};color:#2a1b14;font-size:38px;font-weight:900;border-radius:32px;padding:6px 28px;margin-top:28px">0{n} {lab}</div>{body}<div style="position:absolute;right:90px;bottom:300px;color:{Y};font-size:44px;font-weight:900">{nx}</div></div>'
hide=lambda w:f'<span style="display:inline-block;width:{w}px;height:74px;vertical-align:middle;border-radius:8px;background:repeating-linear-gradient(45deg,{Y} 0 22px,#2a1b14 22px 40px)"></span>'
ph=lambda f,y,h:f'<div class="im" style="height:{h}px;margin-top:40px;border:5px solid {Y};border-radius:28px;background-image:url({D}{f});background-position:50% {y}%"></div>'
big=lambda t,m=44:f'<div style="font-size:80px;font-weight:900;line-height:1.35;margin-top:{m}px">{t}</div>'
A=[(1,'ティザー',ph('g_1_19.jpg',22,600)+big('バリカンのあと、<br>段が残って<br>手が止まる…')+f'<div style="font-size:50px;margin-top:40px">カギは、ラインを {hide(260)} こと？</div>','次で、理由を見せます →'),
(2,'きっかけ',f'<div style="height:150px"></div><span style="border:3px solid {Y};color:{Y};border-radius:30px;font-size:36px;padding:6px 26px">よくある場面</span><div style="background:#fff;color:#2a1b14;border-radius:32px;font-size:56px;font-weight:900;padding:44px 40px;margin-top:32px;line-height:1.4">「シュナウザーの仕上げ、<br>　どこから切ろう…」</div>'+big('迷うほど、<br>立つ時間が長くなる')+f'<div style="font-size:50px;line-height:1.6;margin-top:30px">長くなると、ワンコに負担がかかる。<br><b style="color:{Y}">だから、順番を決めておく。</b></div>','どこが落とし穴？ →'),
(3,'原因','<div style="height:190px"></div>'+big('場所ごとに切ると、<br>ラインがつながらない')+f'<div style="border:3px solid #a89a90;border-radius:24px;font-size:46px;line-height:1.7;padding:36px 40px;margin-top:50px">・刈った所と残した毛の間に、段<br>・お腹のラインと前肢が、別々に<br>・胸のさかい目が、盛り上がる</div>','では、どうつなげる？ →'),
(4,'解決のヒント',ph('g_1_114.6.jpg',42,640)+f'<div style="font-size:54px;font-weight:900;line-height:1.9;margin-top:40px"><span style="color:{Y}">✓</span> 後肢は、セニングでなじませる<br><span style="color:{Y}">✓</span> お腹は、タックアップと {hide(170)}<br><span style="color:{Y}">✓</span> 胸は、{hide(170)} で刈る</div>','くわしくは、リールで →'),
(5,'続きはリール',big('9つの手順は、<br>今日のリールで全部。')+ph('cover.jpg',28,560)+f'<div style="font-size:42px;margin-top:26px;color:{Y};font-weight:900">プロフィールの いちばん左上から</div><div style="border:4px solid {Y};border-radius:28px;font-size:44px;line-height:1.5;padding:26px 36px;margin-top:26px">リールのコメント欄に「仕上げ」で<br>刈り方シートをDMでお送りします<div style="font-size:29px;color:{Y};margin-top:8px;white-space:nowrap">⚠ ストーリーズへの返信ではなく、リールのコメント欄に</div></div>','')]
for n,l,b,x in A: J.append((f'arc_cut_{n}.jpg',1080,1920,2,arc(n,l,b,x)))
with sync_playwright() as p:
  br=p.chromium.launch()
  for nm,w,h,s,ht in J:
    c=br.new_context(viewport={'width':w,'height':h},device_scale_factor=s); pg=c.new_page(); open('x.html','w').write(B+ht); pg.goto(D+'x.html'); pg.wait_for_timeout(200); pg.screenshot(path=nm,type='jpeg',quality=95); c.close()
  pg=br.new_page(viewport={'width':1240,'height':1754}); open('sheet.html','w').write(B.replace('overflow:hidden}','}')+'<style>@page{margin:0;size:1240px 1754px}</style>'+p1+p2); pg.goto(D+'sheet.html'); pg.wait_for_timeout(400)
  pg.pdf(path='karikata_shiage_v1.pdf',width='1240px',height='1754px',print_background=True)
