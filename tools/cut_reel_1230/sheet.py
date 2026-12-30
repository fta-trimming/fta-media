import os
from playwright.sync_api import sync_playwright
D='file://'+os.getcwd()+'/'
K='#231a17';Y='#f6d77a';C='#f3ede3'
B=f'<meta charset=utf-8><style>*{{margin:0;padding:0;box-sizing:border-box}}body{{font-family:"Noto Sans CJK JP";font-weight:700;color:{K}}}.im{{background-size:cover;background-repeat:no-repeat}}b{{font-weight:900}}@page{{margin:0;size:1240px 1754px}}table{{border-collapse:collapse}}</style>'
ST=[('①','ひざまで','nt_02.jpg',45,['<b style="font-size:40px">10mm</b> で刈る','','ひざ（白い丸）','までを刈る']),
('②','ひざからは 下へ','cand/1_55.jpg',55,['ひざからは','<b>下に流す</b>','','✕ 横に流すと','盛り上がりが','できる']),
('③','ひざから下の 後ろ側','nt_04.jpg',55,['<b style="font-size:40px">16mm</b>','','後ろ側は','<b>しっかり</b>刈る']),
('④','ひざから下の 前側','nt_05.jpg',50,['<b style="font-size:40px">16mm</b>','','前側は','足先まで','<b>浮かせて</b>刈る']),
('⑤','ブレンダー','cand/3_20.jpg',50,['しっかり','コーミング','↓','ブレンダーで','<b>出ている毛だけ</b>','切りそろえる'])]
def cell(s,w,h):
  n,t,f,y,tx=s
  return f'<div style="width:{w}px;height:{h}px;background:#fff;border:3px solid {K};border-radius:16px;padding:12px"><div style="background:{K};color:{Y};font-size:30px;font-weight:900;border-radius:10px;padding:5px 16px;white-space:nowrap">{n} {t}</div><div style="display:flex;gap:16px;margin-top:10px"><div class="im" style="flex:none;width:250px;height:{h-90}px;border-radius:8px;background-image:url({D}{f});background-position:50% {y}%"></div><div style="font-size:27px;line-height:1.6;padding-top:14px">{"<br>".join(tx)}</div></div></div>'
def page(p,body): return f'<div style="width:1240px;height:1754px;background:{C};position:relative;page-break-after:always;overflow:hidden"><div style="background:{K};height:158px;padding:26px 60px"><div style="font-size:52px;color:{Y};font-weight:900;line-height:1.2">トイプードルの後肢 足先ふっくら 刈り方シート</div><div style="font-size:24px;color:{C};margin-top:8px">ひざまで 10mm ＋ ひざから下 16mm　　藤原とりみんぐ堂 @naohide_fujiwara　{p}/2</div></div>{body}</div>'
g='display:grid;grid-template-columns:repeat(2,548px);gap:18px;justify-content:center;margin-top:22px'
leg=f'<div style="width:548px;height:500px;background:{K};color:{C};border-radius:16px;padding:26px 32px"><div style="font-size:36px;color:{Y};font-weight:900">見方</div><div style="font-size:27px;line-height:1.8;margin-top:10px"><b style="color:#ffd84a">黄色の矢印</b>　刈る向き<br><b style="color:#fff">◎ 白い丸</b>　ひざ（目印）<br><br><b style="color:{Y}">ひざまで</b>　10mm<br><b style="color:{Y}">ひざから下</b>　16mm<br>後ろ側はしっかり、<br>前側は浮かせて足先まで</div></div>'
p1=page(1,f'<div style="{g}">'+''.join(cell(s,548,700) for s in ST[:4])+f'</div><div style="width:1114px;margin:18px auto 0;font-size:26px;text-align:center;line-height:1.6">ミリ数は今回のトイプードルの一例です。毛量・オーダーに合わせて調整してください。</div>')
ba=lambda f,y,l,k:f'<div style="text-align:center"><span style="display:inline-block;font-size:28px;font-weight:900;padding:4px 22px;border-radius:20px;background:{Y if k else K};color:{K if k else "#fff"}">{l}</span><div class="im" style="margin-top:8px;width:352px;height:470px;border-radius:14px;background-image:url({D}{f});background-position:40% {y}%"></div></div>'
th=f'style="background:{K};color:{Y};font-size:24px;padding:10px 6px;border:2px solid {K}"'
td=f'style="height:66px;border:2px solid {K};background:#fff"'
tab=f'<table style="width:1114px;margin:16px auto 0"><tr>'+''.join(f'<th {th}>{h}</th>' for h in ['日付','ワンコ','ひざまで','ひざから下','足先ふっくら<br>○△×','次に気をつける所'])+'</tr>'+''.join('<tr>'+''.join(f'<td {td}></td>' for _ in range(6))+'</tr>' for _ in range(4))+'</table>'
p2=page(2,f'<div style="display:flex;gap:18px;justify-content:center;margin-top:22px">{cell(ST[4],548,500)}<div style="width:548px;height:500px;background:#fff;border:3px solid {K};border-radius:16px;padding:18px 24px"><div style="background:{K};color:{Y};font-size:30px;font-weight:900;border-radius:10px;padding:5px 16px">流れ</div><div style="font-size:30px;line-height:1.75;margin-top:12px">① ひざまで 10mm<br>② ひざからは 下へ流す<br>③ 後ろ側 16mm しっかり<br>④ 前側 16mm 浮かせて<br>⑤ コーミング → ブレンダー</div></div></div><div style="display:flex;gap:18px;justify-content:center;margin-top:20px">{ba("cand/1_3.4.jpg",75,"刈る前",0)}{ba("cand/2_47.jpg",75,"アタッチメント後",0)}{ba("cand/3_54.5.jpg",75,"仕上げ",1)}</div><div style="width:1114px;margin:22px auto 0;font-size:30px;font-weight:900">記録　<span style="font-size:24px;font-weight:700">1頭ごとに1行。ミリ数と、足先がふっくらしたかを書く</span></div>{tab}')
with sync_playwright() as p:
  br=p.chromium.launch(args=['--allow-file-access-from-files']); pg=br.new_page(viewport={'width':1240,'height':1754})
  open('sheet.html','w').write(B+p1+p2); pg.goto(D+'sheet.html'); pg.wait_for_timeout(600)
  pg.pdf(path='karikata_ashisaki_v1.pdf',width='1240px',height='1754px',print_background=True)
  c=br.new_context(viewport={'width':1240,'height':1754},device_scale_factor=2); q=c.new_page()
  for i,h in enumerate([p1,p2],1):
    open('x.html','w').write(B+h); q.goto(D+'x.html'); q.wait_for_timeout(400); q.screenshot(path=f'sheet_{i}.jpg',type='jpeg',quality=95)
