from playwright.sync_api import sync_playwright
f=lambda s,m:min(m,int(980/len(s)))
a,b='中の血管は切らない','少しずつ、こまめに'
h=f'''<html><body style="margin:0;width:1080px;height:1920px;font-family:'Noto Sans CJK JP';font-weight:900;background:transparent">
<div style="position:absolute;left:0;top:0;width:1080px;height:560px;background:#24402f"></div><div style="position:absolute;left:0;top:560px;width:1080px;height:10px;background:#f6d77a"></div>
<div style="position:absolute;left:0;top:165px;width:1080px;text-align:center;color:#fff;font-size:{f(a,112)}px;line-height:1.2">{a}</div>
<div style="position:absolute;left:0;top:318px;width:1080px;text-align:center;color:#f6d77a;font-size:{f(b,156)}px;line-height:1.2">{b}</div>
<div style="position:absolute;left:0;top:1740px;width:1080px;height:180px;background:#24402f;color:#fff;font-size:34px;text-align:center;line-height:110px">@fta_trimming　<span style="font-size:26px;opacity:.75">模式図</span></div>
<svg style="position:absolute;left:0;top:0" width=1080 height=1920><line x1=640 y1=720 x2=800 y2=948 stroke="#c94b55" stroke-width=7 /><circle cx=800 cy=948 r=12 fill="#c94b55" stroke="#fff" stroke-width=4 /><rect x=500 y=630 width=210 height=100 rx=22 fill="#c94b55"/><text x=605 y=702 font-size=62 font-weight=900 fill="#fff" text-anchor=middle>血管</text></svg></body></html>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'); g=b.new_page(viewport={'width':1080,'height':1920}); g.set_content(h); g.wait_for_timeout(300); g.screenshot(path='card.png',omit_background=True); b.close()
