# 1月のイメージキャラ案（12/28）。12月のシュナちゃんと同じ四角い形で描く。
def dog(base, line, white, ear, tail_curl=True, brows=None, big_ears=False, inner='#f2b5b5'):
    s=[f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='60 0 520 580' width='520' height='580'>",
       "<ellipse cx='320' cy='553' rx='235' ry='16' fill='#000' opacity='.16'/>"]
    if tail_curl:
        s.append(f"<path d='M500,262 Q560,230 530,185 Q500,150 470,190' fill='none' stroke='{line}' stroke-width='34' stroke-linecap='round'/>")
        s.append(f"<path d='M500,262 Q560,230 530,185 Q500,150 470,190' fill='none' stroke='{base}' stroke-width='22' stroke-linecap='round'/>")
        s.append(f"<path d='M520,200 Q505,175 485,195' fill='none' stroke='{white}' stroke-width='10' stroke-linecap='round'/>")
    else:
        s.append(f"<path d='M494,259 Q526,225 516,182' fill='none' stroke='{line}' stroke-width='25' stroke-linecap='round'/><path d='M494,259 Q526,225 516,182' fill='none' stroke='{base}' stroke-width='16' stroke-linecap='round'/>")
    for x in (237.5,297.5,410,468.5):
        s.append(f"<rect x='{x}' y='390' width='49.5' height='154' rx='13.5' fill='{base}' stroke='{line}' stroke-width='6'/>")
        s.append(f"<rect x='{x+3}' y='500' width='43.5' height='41' rx='10' fill='{white}'/>")
    s.append(f"<rect x='230' y='250' width='286.5' height='159' rx='31.5' fill='{base}' stroke='{line}' stroke-width='6'/>")
    s.append(f"<path d='M233,358 L513.5,358 L513.5,381 Q513.5,408 486.5,408 L260,408 Q233,408 233,381 Z' fill='{white}' stroke='{line}' stroke-width='6'/>")
    # ears
    if big_ears:
        s.append(f"<polygon points='120,150 105,20 215,85' fill='{base}' stroke='{line}' stroke-width='6' stroke-linejoin='round'/><polygon points='133,125 125,50 190,90' fill='{inner}'/>")
        s.append(f"<polygon points='355,150 370,20 260,85' fill='{base}' stroke='{line}' stroke-width='6' stroke-linejoin='round'/><polygon points='342,125 350,50 285,90' fill='{inner}'/>")
    else:
        s.append(f"<polygon points='132,95 150,15 215,70' fill='{base}' stroke='{line}' stroke-width='6' stroke-linejoin='round'/><polygon points='150,80 158,38 195,70' fill='{ear}'/>")
        s.append(f"<polygon points='343,95 325,15 260,70' fill='{base}' stroke='{line}' stroke-width='6' stroke-linejoin='round'/><polygon points='325,80 317,38 280,70' fill='{ear}'/>")
    s.append(f"<rect x='119' y='55' width='237' height='251' rx='54' fill='{base}' stroke='{line}' stroke-width='6'/>")
    s.append(f"<path d='M150,200 Q237.5,170 325,200 L325,270 Q310,330 237.5,330 Q165,330 150,270 Z' fill='{white}'/>")
    if brows:
        s.append(f"<ellipse cx='195' cy='132' rx='14' ry='9' fill='{brows}'/><ellipse cx='280' cy='132' rx='14' ry='9' fill='{brows}'/>")
    s.append("<circle cx='195.5' cy='162' r='10' fill='#111'/><circle cx='279.5' cy='162' r='10' fill='#111'/><circle cx='198' cy='159' r='3' fill='#fff'/><circle cx='282' cy='159' r='3' fill='#fff'/>")
    s.append("<ellipse cx='237.5' cy='205' rx='20' ry='14' fill='#111'/><path d='M222,232 Q237.5,246 253,232' fill='none' stroke='#111' stroke-width='5' stroke-linecap='round'/>")
    s.append("<circle cx='165' cy='225' r='13' fill='#f2b5b5' opacity='.85'/><circle cx='310' cy='225' r='13' fill='#f2b5b5' opacity='.85'/>")
    s.append("</svg>")
    return "\n".join(s)
C={'shiba':dog('#d98a3d','#7a4518','#fbf3e6','#fbf3e6'),
   'kuroshiba':dog('#2f2926','#141110','#fbf3e6','#fbf3e6',brows='#e0a35c'),
   'chihuahua':dog('#f0d2a2','#9a7146','#fffaf0','#f2b5b5',tail_curl=False,big_ears=True)}
for k,v in C.items(): open(k+'.svg','w').write(v)
cards=[('shiba','A　柴犬（赤柴）','（おすすめ）前に決めた1月の子。お正月らしい'),('kuroshiba','B　黒柴','白いほっぺと茶色のまゆ。きりっとした印象'),('chihuahua','C　チワワ','大きな耳。2月の予定を早める案')]
html="<html><body style='margin:0;background:#24402f;font-family:Noto Sans CJK JP'><div style='display:flex;gap:30px;padding:50px 40px;width:1720px'>"
for k,t,s in cards:
    html+=f"<div style='background:#e8f2ec;border-radius:28px;width:540px;padding:24px;text-align:center'><img src='{k}.svg' style='width:440px'><div style='font-size:44px;font-weight:900;color:#24402f'>{t}</div><div style='font-size:26px;color:#333;margin-top:8px'>{s}</div></div>"
html+="</div><div style='color:#f6d77a;font-size:34px;font-weight:900;padding:0 40px 40px'>1月のイメージキャラ案（リール・カード・note見出し画像の犬）</div></body></html>"
open('sheet.html','w').write(html)
