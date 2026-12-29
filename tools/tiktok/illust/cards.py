from playwright.sync_api import sync_playwright
C=[("爪、放っておくと","肉球に刺さる"),("歩くたびに","指のつけ根が痛い"),("肉球まで","形が変わる"),("床に触れたら","切りどき"),("中の血管も伸びる","少しずつ、こまめに")]
def html(a,b):
    f=lambda s,m:min(m,int(980/len(s)))
    return f'''<html><body style="margin:0;width:1080px;height:1920px;font-family:'Noto Sans CJK JP';font-weight:900;background:transparent">
<div style="position:absolute;left:0;top:0;width:1080px;height:560px;background:#24402f"></div>
<div style="position:absolute;left:0;top:560px;width:1080px;height:10px;background:#f6d77a"></div>
<div style="position:absolute;left:0;top:165px;width:1080px;text-align:center;color:#fff;font-size:{f(a,112)}px;line-height:1.2">{a}</div>
<div style="position:absolute;left:0;top:318px;width:1080px;text-align:center;color:#f6d77a;font-size:{f(b,156)}px;line-height:1.2">{b}</div>
<div style="position:absolute;left:0;top:1740px;width:1080px;height:180px;background:#24402f;color:#fff;font-size:34px;text-align:center;line-height:110px">@fta_trimming　<span style="font-size:26px;opacity:.75">模式図</span></div></body></html>'''
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
    for i,(x,y) in enumerate(C,1):
        pg.set_content(html(x,y)); pg.wait_for_timeout(200); pg.screenshot(path=f'c{i}.png',omit_background=True)
    b.close()
