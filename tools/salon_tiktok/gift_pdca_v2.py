from playwright.sync_api import sync_playwright
import subprocess, os
G='#24402f';G2='#3d6b4f';LG='#e8f2ec';Y='#f6d77a';CR='#fffaf0';R='#c8700a'
css=f"""
@page{{size:A4;margin:0}}*{{box-sizing:border-box}}body{{margin:0;font-family:'Noto Sans CJK JP';color:{G}}}
.page{{width:794px;height:1123px;padding:46px 52px;position:relative;background:{CR};page-break-after:always;overflow:hidden}}
.top{{display:flex;justify-content:space-between;font-size:12px;letter-spacing:1px;color:{G2}}}
.tag{{display:inline-block;background:{G2};color:#fff;font-weight:700;font-size:15px;padding:6px 16px;border-radius:20px;margin-top:18px}}
h1{{font-size:40px;line-height:1.25;margin:14px 0 6px;font-weight:900}} .y{{background:linear-gradient(transparent 55%,{Y} 55%)}}
.lead{{font-size:15px;line-height:1.7;margin:0 0 10px}}
.foot{{position:absolute;bottom:28px;left:52px;right:52px;display:flex;justify-content:space-between;font-size:12px;color:{G2}}}
.box{{background:#fff;border:3px solid {G2};border-radius:18px;text-align:center;font-weight:900}}
.note{{background:{LG};border-radius:14px;padding:14px 18px;font-size:14px;line-height:1.7}}
.stamp{{width:118px;height:118px;border-radius:50%;border:4px dashed {G2};display:flex;flex-direction:column;align-items:center;justify-content:center;background:#fff}}
.stamp b{{font-size:22px}} .stamp span{{font-size:12px;color:{G2}}}
.row{{display:grid;grid-template-columns:70px 1fr 1fr 1fr;border-bottom:1px solid #cfd8d2;font-size:13px;min-height:44px;align-items:center}}
.row.h{{background:{G2};color:#fff;font-weight:700;border:none;border-radius:8px 8px 0 0}} .row div{{padding:6px 8px}}
"""
loop=f"""<svg viewBox='-20 0 730 560' width='660' height='506'>
<defs><marker id='a' markerWidth='5' markerHeight='5' refX='5' refY='5' viewBox='0 0 10 10' orient='auto'><path d='M0,0 L10,5 L0,10 z' fill='{G2}'/></marker></defs>
<circle cx='345' cy='280' r='190' fill='none' stroke='{LG}' stroke-width='40'/>
<path d='M 450 120 A 190 190 0 0 1 525 230' fill='none' stroke='{G2}' stroke-width='8' marker-end='url(#a)'/>
<path d='M 525 330 A 190 190 0 0 1 450 440' fill='none' stroke='{G2}' stroke-width='8' marker-end='url(#a)'/>
<path d='M 240 440 A 190 190 0 0 1 165 330' fill='none' stroke='{G2}' stroke-width='8' marker-end='url(#a)'/>
<path d='M 165 230 A 190 190 0 0 1 240 120' fill='none' stroke='{G2}' stroke-width='8' marker-end='url(#a)'/>
"""
for x,y,n,t,s in [(345,70,'①','やってみる','今日の1頭で'),(600,280,'②','見る','今の立ち位置'),(345,490,'③','考える','直す所を1つ'),(90,280,'④','次へ','明日ためす')]:
    loop+=f"<rect x='{x-95}' y='{y-55}' width='190' height='110' rx='20' fill='#fff' stroke='{G2}' stroke-width='4'/><text x='{x}' y='{y-8}' font-size='30' font-weight='900' fill='{G}' text-anchor='middle'>{n} {t}</text><text x='{x}' y='{y+30}' font-size='18' fill='{G2}' text-anchor='middle'>{s}</text>"
loop+=f"<text x='345' y='270' font-size='26' font-weight='900' fill='{R}' text-anchor='middle'>ぐるぐる</text><text x='345' y='305' font-size='26' font-weight='900' fill='{R}' text-anchor='middle'>回しつづける</text></svg>"
fork=f"""<div style='display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:6px'>
<div class='note' style='background:#fff7dc'><b>できた日</b><br>→ どこまでできた？<br>→ 次は、もう少し上をめざす</div>
<div class='note' style='background:#fde9dc'><b>できなかった日</b><br>→ どこで止まった？<br>→ 今の場所が分かれば、前に進んでいる</div></div>"""
p1=f"""<div class='page'><div class='top'><span>FUJIWARA TRIMMING ACADEMY</span><span>1 / 2</span></div>
<div class='tag'>🎁 7日つづける ふりかえりフロー</div>
<h1>「できた」で終わると<br><span class='y'>そこで止まる</span></h1>
<p class='lead'>できた日も、できなかった日も、まず今の立ち位置を見る。そこから直す所を1つ決めて、また回します。</p>
<div style='display:flex;justify-content:center'>{loop}</div>{fork}
<div class='note' style='margin-top:14px'><b>PDCA、つまり継続的改善（よくすることを、ずっと続けること）。</b></div>
<div class='foot'><span>2ページ目：7日スタンプ帳</span><span>@fujiwara__trimming</span></div></div>"""
stamps=''.join(f"<div style='display:flex;flex-direction:column;align-items:center;gap:6px'><div class='stamp'><b>{i}日目</b><span>回せたら<br>ぬる</span></div></div>" for i in range(1,8))
rows="<div class='row h'><div>日</div><div>やってみたこと</div><div>今の立ち位置</div><div>次に直す所1つ</div></div>"+"<div class='row' style='background:#fff7dc'><div>（例）</div><div>シャンプー</div><div>25分</div><div>すすぎの順番</div></div>"+''.join(f"<div class='row'><div>{i}日目</div><div></div><div></div><div></div></div>" for i in range(1,8))
p2=f"""<div class='page'><div class='top'><span>FUJIWARA TRIMMING ACADEMY</span><span>2 / 2</span></div>
<div class='tag'>7日スタンプ帳</div>
<h1>1日1回、<span class='y'>ぐるっと回せたら</span><br>丸をぬる</h1>
<p class='lead'>同じことを7日つづけます。うまくいかなかった日も、今の立ち位置を書けたら丸をぬってOKです。</p>
<div style='display:grid;grid-template-columns:repeat(4,1fr);gap:14px;justify-items:center;margin:10px 0 18px'>{stamps}<div style='display:flex;align-items:center;justify-content:center;font-weight:900;font-size:20px;color:{R};text-align:center'>7つ<br>そろったら<br>次のテーマへ</div></div>
<div style='background:#fff;border-radius:10px;overflow:hidden;border:1px solid #cfd8d2'>{rows}</div>
<div class='foot'><span>保存して、7日間つづけてね</span><span>@fujiwara__trimming</span></div></div>"""
html=f"<!doctype html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{p1}{p2}</body></html>"
open('kit.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':794,'height':1123},device_scale_factor=2160/794)
    pg.goto('file://'+os.path.abspath('kit.html')); pg.wait_for_timeout(500)
    pg.pdf(path='tsuzukeru_kit.pdf',format='A4',print_background=True)
    for i,el in enumerate(pg.query_selector_all('.page')):
        el.screenshot(path=f'kit_{i+1}.png'); subprocess.run(['ffmpeg','-v','error','-y','-i',f'kit_{i+1}.png','-q:v','1',f'kit_{i+1}.jpg']); os.remove(f'kit_{i+1}.png')
    b.close()
