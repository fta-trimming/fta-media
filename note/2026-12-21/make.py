import base64, subprocess
from playwright.sync_api import sync_playwright
S=base64.b64encode(open('/home/claude/fm/tools/salon_tiktok/schna/schna.svg','rb').read()).decode()
CSS="""*{margin:0;padding:0;box-sizing:border-box}body{font-family:'Noto Sans CJK JP',sans-serif}
#h{width:1280px;height:670px;background:#24402f;display:flex;padding:56px 60px;position:relative;overflow:hidden}
#h .l{width:760px;color:#fff;display:flex;flex-direction:column;justify-content:center}
.tag{align-self:flex-start;background:#f6d77a;color:#24402f;font-weight:900;font-size:30px;padding:6px 20px;border-radius:10px}
h1{font-size:50px;line-height:1.3;margin:28px 0 22px;font-weight:900}h1 .y{color:#f6d77a}
#h p{font-size:30px;color:#dfe9e2;font-weight:700}
#h img{position:absolute;right:40px;bottom:20px;height:430px}
.f{width:900px;background:#f6f3ec;padding:36px 40px}
.f h2{font-size:38px;color:#24402f;font-weight:900;margin-bottom:22px}
.row{display:flex;gap:16px;align-items:stretch}
.st{flex:1;background:#fff;border-radius:18px;padding:22px 14px;text-align:center;box-shadow:0 2px 8px rgba(0,0,0,.08)}
.st b{display:block;font-size:46px;color:#3d6b4f}.st .a{font-size:30px;font-weight:900;color:#24402f;margin-top:6px}.st .s{font-size:22px;color:#666;margin-top:8px;line-height:1.5}
.st.hi{background:#fff7dc;border:4px solid #3d6b4f}
.ar{display:flex;align-items:center;font-size:40px;color:#3d6b4f;font-weight:900}
.nt{margin-top:20px;font-size:25px;color:#333;line-height:1.6;font-weight:500}
.ng{background:#fde3de;color:#c8371f}.ok{background:#e8f2ec;color:#24402f}
.bub{border-radius:18px;padding:16px 12px;font-size:26px;font-weight:900;margin-top:12px}
"""
H=f"""<div id='h'><div class='l'><span class='tag'>トリミングサロンの新人育成</span><h1>新人トリマーの育成で<br>大切なこと<br><span class='y'>様子を見ながら、<br>何度でも伝える</span></h1><p>昨日できたことが、今日できない日もある</p></div><img src='data:image/svg+xml;base64,{S}'></div>"""
F1="""<div class='f' id='f1'><h2>「やる気が足りない」と決めつけない</h2><div class='row'>
<div class='st' style='flex:1.1'><div class='bub ng'>×「やる気が足りない」<br>×「気持ちの問題だ」</div><div class='s' style='font-size:24px;margin-top:16px'>→ 萎縮して、分からないことも<br>聞きづらくなる</div></div>
<div class='st hi' style='flex:1.1'><div class='bub ok'>○「そういう日もある」</div><div class='s' style='font-size:24px;margin-top:16px'>→ どこで手が止まっているか<br>何に迷っているかを見る</div></div></div>
<div class='nt'>新人のうちは、慣れない仕事や緊張の中で、安定して動けるようになるまで時間がかかります。</div></div>"""
F2="""<div class='f' id='f2'><h2>分かる・できる・声なしでできる</h2><div class='row'>
<div class='st'><b>①</b><div class='a'>分かる</div><div class='s'>説明を<br>聞いて</div></div><div class='ar'>→</div>
<div class='st'><b>②</b><div class='a'>できる</div><div class='s'>自分で<br>やってみて</div></div><div class='ar'>→</div>
<div class='st hi'><b>③</b><div class='a'>声なしで<br>できる</div><div class='s'>声をかけられ<br>なくても</div></div></div>
<div class='nt'>この間には、何度も練習する時間が必要です。「何回も言っているのに」と思ったら、今どこまで分かっていて、何を意識しているかを聞き、次に意識することを1つにしぼって伝えます。</div></div>"""
F3="""<div class='f' id='f3'><h2>その日の出来より、変化を見る</h2><div class='row'>
<div class='st'><div class='a' style='color:#888'>はじめ</div><div class='bub ng' style='font-size:28px'>迷う時間：長い</div><div class='s'>何度も手が止まる</div></div><div class='ar'>→</div>
<div class='st hi'><div class='a'>数日・数週間後</div><div class='bub ok' style='font-size:28px'>迷う時間：短い</div><div class='s'>自分でできる場面がふえた</div></div></div>
<div class='nt'>（例）ドライで迷っていたら「まずはここから乾かそう」。次の日も迷っていたら、同じことでもその場でもう一度。犬の安全に関わる場面は、すぐに手を止め、落ち着いてから理由を伝えます。</div></div>"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium'); pg=b.new_page(device_scale_factor=2,viewport={'width':1400,'height':900})
    pg.set_content(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{H}{F1}{F2}{F3}</body></html>"); pg.wait_for_timeout(500)
    for i,n in [('h','00'),('f1','01'),('f2','02'),('f3','03')]:
        pg.locator('#'+i).screenshot(path=f'{n}.png')
        subprocess.run(['ffmpeg','-v','error','-y','-i',f'{n}.png','-q:v','1',f'note_1221_{n}.jpg'],check=True)
    b.close()
