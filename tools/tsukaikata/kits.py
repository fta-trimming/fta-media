import sys,os
sys.path.insert(0,'/home/claude/fta-media/tools/salon_tiktok')
import gift_w1123 as B
import gift_w1228 as W
G='#24402f';G2='#3d6b4f';LG='#e8f2ec';Y='#f6d77a';R='#c8700a'
def head(i,n=3): return f"<div class='top2'><span>FUJIWARA TRIMMING ACADEMY</span><span>{i} / {n}</span></div>"
EX=f"""
.top2{{display:flex;justify-content:space-between;font-size:9pt;letter-spacing:.5px;color:{G2};margin-bottom:5mm}}
.fx{{background:#fff;border:3px solid {G2};border-radius:16px;padding:8px 18px;font-weight:800;font-size:17px;line-height:1.5}}
.ar{{text-align:center;color:{G2};font-size:18px;line-height:1;margin:4px 0;font-weight:900}}
.nm{{display:inline-block;width:32px;height:32px;border-radius:50%;background:{G2};color:#fff;text-align:center;line-height:32px;margin-right:10px;font-size:17px}}
.ln{{display:flex;align-items:center;border-bottom:2px dashed #9db5a6;height:46px;font-size:15px}} .ln b{{width:170px;color:{G2}}} .ln i,.pb i{{font-style:normal;flex:1;position:relative;height:100%;display:block}}
.pb{{background:#fff;border:4px solid {G2};border-radius:20px;height:158px;margin-top:14px;padding:12px 20px;position:relative}} .pb b{{font-size:22px;color:{G2};display:block;height:34px}} .pb i{{height:90px}}
.wk{{display:flex;align-items:center;height:62px;border-bottom:1px solid #cfd8d2}} .wk .d{{width:150px;font-size:16px;font-weight:700;position:relative;height:100%;display:flex;align-items:center;justify-content:flex-end;padding-right:16px}} .wk .d i{{position:absolute;left:4px;top:0;height:100%;width:80px;font-style:normal}}
.paw{{width:44px;height:44px;margin-right:9px}} .paw *{{fill:#fff;stroke:{G2};stroke-width:3.5}} .paw.on *{{fill:{R};stroke:{R}}}
.pn{{background:#fff;border:3px solid {LG};border-radius:18px;display:flex;gap:18px;align-items:center;padding:12px 18px;margin-top:12px;height:196px}} .pn p{{font-size:20px;font-weight:900;line-height:1.5;margin:0}} .pn small{{font-size:14px;font-weight:500;color:#555;display:block;margin-top:6px;line-height:1.6}}
.lq{{background:{G};color:#fff;margin:-16mm -15mm 0;padding:20mm 15mm 12mm}} 
"""
PAW="<ellipse cx='22' cy='29' rx='11' ry='9'/><circle cx='8' cy='18' r='4.5'/><circle cx='17' cy='10' r='4.5'/><circle cx='27' cy='10' r='4.5'/><circle cx='36' cy='18' r='4.5'/>"
def paw(on=False): return f"<svg class='paw{' on' if on else ''}' viewBox='0 0 44 44'>{PAW}</svg>"
def foot(l): return B.foot(l)
def linepage(kw,nm):
    return f"""<div class='lq'><div style='color:{Y};font-weight:700;font-size:15px'>📩 公式LINE「藤原とりみんぐ堂」</div><h1 style='color:#fff;margin:8px 0 0'>このシートの<br>使い方動画をお届けします</h1></div>
<div style='margin-top:12mm;font-size:17px;line-height:2'><b>① 下のQRかボタンから、LINEに登録</b><br><b>② トークで <span style='background:{Y};padding:3px 14px;border-radius:8px;font-size:22px'>{kw}</span> と送る</b><br>→ 「{nm}」の使い方動画が届きます</div>
<div style='margin-top:10mm;background:{LG};border:2px solid {G2};border-radius:18px;padding:22px;display:flex;gap:28px;align-items:center'><img src='file:///home/claude/tk/qr.png' style='width:200px'><div><a href='https://lin.ee/sBcMMtSJ' style='display:inline-block;background:{G2};color:#fff;text-decoration:none;font-weight:800;font-size:20px;padding:16px 28px;border-radius:12px'>LINEで登録する →</a><div style='font-size:15px;margin-top:14px;line-height:1.8;color:#444'>ID：@fujiwaratrim<br>https://lin.ee/sBcMMtSJ</div></div></div>
<p class='lead' style='margin-top:10mm'>登録すると、60分のアタッチメントセミナー動画もお届けしています。</p>"""+foot('保存して見返してね')
arrow="<div class='ar'>▼</div>"
au1=W.tag('🎁 合う人を言葉にするシート')+f"""<h1>採用の前に<br><span class='y'>「合う人」を言葉にする</span></h1>
<div style='margin-top:14px'>
<div class='fx' id='f1'><span class='nm'>1</span>3行で書く
<div class='ln'><b>大事にしていること</b><i></i></div><div class='ln'><b>合う人</b><i></i></div><div class='ln'><b>合わない人</b><i></i></div></div>{arrow}
<div class='fx' id='f2'><span class='nm'>2</span>求人に「合う人」も「合わない人」も書く</div>{arrow}
<div class='fx' id='f3'><span class='nm'>3</span>見学・体験の日をつくる</div>{arrow}
<div class='fx' id='f4'><span class='nm'>4</span>面接で、全員に同じ質問をする</div>{arrow}
<div class='fx' id='f5' style='background:{Y};border-color:{R};text-align:center;font-size:21px'>1の3行と、合っている？</div>
<div style='display:flex;gap:18px;margin-top:4px;text-align:center'><div style='flex:1'><div class='ar'>▼ はい</div><div class='fx' id='f6' style='background:{LG}'>採用へ進む</div></div><div style='flex:1'><div class='ar' style='color:{R}'>▼ いいえ</div><div class='fx' id='f7' style='background:#fde9dc;border-color:{R}'>「とりあえず採用」にしない</div></div></div></div>
<div class='hint' style='margin-top:14px'><b>離職率（りしょくりつ）＝辞めていく人の割合。</b><br>人が足りない個人店ほど「とりあえず採用」になりやすく、それが離職率を高める原因になることもあります。</div>"""+foot('2ページ目：面接のときに見るポスター')
au2=W.tag('面接のときに見るポスター')+f"""<h1>うちのお店の<span class='y'>3行</span></h1><p class='lead'>大きく書いて、面接のときに見える所に貼ります。求人にも、同じ言葉を使います。</p>
<div class='pb' id='b1'><b>大事にしていること</b><i></i></div><div class='pb' id='b2'><b>合う人</b><i></i></div><div class='pb' style='border-color:{R}'><b style='color:{R}'>合わない人</b><i></i></div>
<div style='font-weight:900;font-size:20px;margin-top:20px;color:{G}'>全員に聞く、同じ質問</div><div class='ln' id='q1'><b style='width:44px'>①</b><i></i></div><div class='ln' id='q2'><b style='width:44px'>②</b><i></i></div><div class='ln'><b style='width:44px'>③</b><i></i></div>"""+foot('保存して見返してね')
shop=f"<svg width='230' height='168' viewBox='0 0 230 168'><rect x='0' y='112' width='230' height='56' rx='8' fill='{G2}'/><circle cx='52' cy='66' r='20' fill='#f1c9a5'/><path d='M22 112 q30 -46 60 0z' fill='{Y}'/><circle cx='186' cy='70' r='18' fill='#f1c9a5'/><path d='M158 112 q28 -42 56 0z' fill='#9db5a6'/><rect x='70' y='2' width='130' height='42' rx='12' fill='#fff' stroke='{G2}' stroke-width='3'/><path d='M84 42 l-12 14 l26 -14z' fill='#fff' stroke='{G2}' stroke-width='3'/><rect x='84' y='38' width='22' height='6' fill='#fff'/><text x='135' y='29' font-size='17' font-weight='900' text-anchor='middle' fill='{G}'>次は この週</text></svg>"
def calsvg():
    s=f"<svg width='230' height='168' viewBox='0 0 230 168'><rect x='4' y='8' width='222' height='154' rx='12' fill='#fff' stroke='{G2}' stroke-width='4'/><rect x='4' y='8' width='222' height='30' rx='12' fill='{G2}'/><text x='115' y='30' font-size='17' font-weight='900' fill='#fff' text-anchor='middle'>2月</text>"
    for r in range(4):
        if r==0: s+=f"<rect x='12' y='44' width='206' height='27' rx='6' fill='{Y}'/>"
        for c in range(7): s+=f"<rect x='{17+c*29}' y='{47+r*28}' width='23' height='21' rx='4' fill='{'#fff' if r==0 else LG}'/>"
    return s+f"<path d='M196 74 v-44 l26 11 l-26 11' fill='{R}' stroke='{R}' stroke-width='3'/></svg>"
def fill():
    s=f"<svg width='230' height='168' viewBox='0 0 230 168'>"
    for r,n in enumerate([5,5,4,5]):
        s+=f"<text x='0' y='{28+r*42}' font-size='15' font-weight='700' fill='{G}'>{r+1}週</text>"
        for c in range(5): s+=f"<g transform='translate({40+c*38},{4+r*42}) scale(.8)' fill='{R if c<n else '#fff'}' stroke='{R if c<n else '#9db5a6'}' stroke-width='3'>{PAW}</g>"
    return s+"</svg>"
yo1=W.tag('🎁 次はこの週 予約カレンダー')+f"""<h1>来店の間隔がそろうと<br><span class='y'>予約表の先が埋まる</span></h1><p class='lead'>数週間先の予約表が先に埋まると、休みやシフトも決めやすくなり、お店が落ち着きます。</p>
<div class='pn' id='p1'>{shop}<p><span class='nm'>1</span>お帰りのときに伝える<small>「次は この週ですね」と、次に来る週を言う<br>（おすすめは1か月に1回）</small></p></div>
<div class='pn' id='p2'>{calsvg()}<p><span class='nm'>2</span>その週に印をつける<small>2ページ目の、その週の肉球を1つぬる</small></p></div>
<div class='pn' id='p3'>{fill()}<p><span class='nm'>3</span>埋まっていくのを見る<small>先の週が見えると、休みやシフトも<br>決めやすくなる</small></p></div>
<div class='hint' style='margin-top:16px'><b>平準化（へいじゅんか）＝忙しさを毎週ならすこと。</b><br>来店の間隔がそろうと、忙しい週と空いている週の差が小さくなります。</div>"""+foot('2ページ目：肉球の予約カレンダー')
yo2=W.tag('肉球の予約カレンダー')+f"""<h1>1頭きまったら<br><span class='y'>肉球を1つぬる</span></h1><p class='lead'>左に週の日付を書きます。「次はこの週」がきまったら、その週の肉球を1つぬります。</p><div style='margin-top:14px'>"""+''.join(f"<div class='wk'><div class='d'><i></i>の週</div>{''.join(paw() for _ in range(10))}</div>" for _ in range(11))+"</div>"+foot('保存して見返してね')
K={}
for d,k,kw in [('2026-12-28','karte','カルテ'),('2026-12-29','hitobun','1文'),('2026-12-30','tenaoshi','手直し'),('2026-12-31','isshukan','1週間')]:
    g=W.GW.G[d]; K[k]=dict(date=d,kw=kw,name=g['name'],file=g['file']+'_line',pages=[p for p in g['pages']])
K['auhito']=dict(date='2027-01-01',kw='合う人',name='合う人を言葉にするシート',file='auhito_flow_line',pages=[au1,au2])
K['yoyaku']=dict(date='2027-01-02',kw='カレンダー',name='次はこの週 予約カレンダー',file='yoyaku_nikukyu_line',pages=[yo1,yo2])

# 1/4 の週（12/30 の「来週の分を先に作る」係）
import gift_w0104 as W4
for d,k,kw in [('2027-01-04','junban','順番'),('2027-01-05','iriguchi','入口'),('2027-01-06','zenkai','前回'),('2027-01-08','kata','型'),('2027-01-09','nikagetsu','2か月')]:
    g=W4.GW.G[d]; K[k]=dict(date=d,kw=kw,name=g['name'],file=g['file']+'_line',pages=[p for p in g['pages']])
# 1/7 PDCA（12/24 のシートは gift/2027-01-pdca/tsuzukeru_kit.pdf のまま。使い方動画のための同じ中身のページ）
ts1=W.tag('🎁 7日つづける ふりかえりフロー')+"<h1>「できた」で終わると<br><span class='y'>そこで止まる</span></h1><p class='lead'>できた日も、できなかった日も、まず今の立ち位置を見る。そこから直す所を1つ決めて、また回します。</p>"+W.steps(['やってみる<br>今日の1頭で','見る<br>今の立ち位置','考える<br>直す所を1つ','次へ<br>明日ためす'])+B.checks(['今日やったことを書いた','今の立ち位置（時間・回数）を書いた','次に直す所を、1つだけ決めた','次にためす日を決めた'])+"<div class='hint'><b>PDCA、つまり継続的改善（よくすることを、ずっと続けること）。</b><br>できなかった日も、今の場所が分かれば前に進んでいます。</div>"+foot('2ページ目：7日スタンプ帳')
ts2=W.tag('7日スタンプ帳')+"<h1>1日1回、<span class='y'>ぐるっと回せたら</span><br>丸をぬる</h1><p class='lead'>同じことを7日つづけます。うまくいかなかった日も、今の立ち位置を書けたら丸をぬってOKです。</p>"+B.table(['日','やってみたこと','今の立ち位置','次に直す所1つ','回せた ○'],['（例）','シャンプー','25分','すすぎの順番','○'],7,['12%','24%','20%','28%','16%'])+foot('保存して、7日間つづけてね')
K['tsuzukeru']=dict(date='2027-01-07',kw='つづける',name='7日つづける ふりかえりフロー',file='tsuzukeru_kit_line',pages=[ts1,ts2])
CSS=B.CSS+EX
def page(k,i):
    ps=K[k]['pages']+[linepage(K[k]['kw'],K[k]['name'])]
    return f"<div class='page'>{head(i+1) if i<2 else ''}{ps[i]}</div>"
if __name__=='__main__':
    from playwright.sync_api import sync_playwright
    import subprocess
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--allow-file-access-from-files'])
        for k in sys.argv[1:] or K:
            os.makedirs(f'kit/{k}',exist_ok=True); open(f'kit/{k}/k.html','w').write(f"<!doctype html><meta charset=utf-8><style>{CSS}</style><body>{''.join(page(k,i) for i in range(3))}")
            g=b.new_page(viewport={'width':794,'height':1123},device_scale_factor=2160/794); g.goto(f'file:///home/claude/tk/kit/{k}/k.html'); g.wait_for_timeout(400)
            g.pdf(path=f"kit/{k}/{K[k]['file']}.pdf",format='A4',print_background=True)
            for i,el in enumerate(g.query_selector_all('.page')):
                el.screenshot(path=f'kit/{k}/{i+1}.png')
            g.close(); print(k,subprocess.run(f"pdfinfo kit/{k}/{K[k]['file']}.pdf | grep Pages",shell=True,capture_output=True,text=True).stdout.strip())
        b.close()
