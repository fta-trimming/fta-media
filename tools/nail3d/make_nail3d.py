# 爪のケア（全6回）を 3Dの足で作り直す（12/27 藤原さん「はい」）。
# 文と声は make_nail.py（12/23 藤原さんの資料「爪切りr5.2.2.pptx」）のまま。絵だけ3Dに入れかえ、②③に場面を足す。
# 使い方: python3 make_nail3d.py specs  → node render.js specs.json out3d → python3 make_nail3d.py json → build_zagaku.py
import json, os, sys, copy
sys.path.insert(0, '/home/claude/fta-media/tools/zagaku')
import make_nail as MN
from nail_ill import *
HERE = os.path.dirname(os.path.abspath(__file__)); OUT3 = f'{HERE}/out3d'
Yc = '#f6d77a'; Rc = '#e0412f'; CR = '#f3ede3'; BR = '#231a17'

def ax(a, k): return '${A.%s.%s}' % (a, k)
def lab(x, y, s, bg=Rc, fg='#fff', fs=40):
    w = int(len(s) * fs * 1.02 + 44)
    return (f"<rect x='{x}' y='{y}' width='{w}' height='{fs+28}' rx='16' fill='{bg}'/>"
            f"<text x='{x + w/2}' y='{y + fs + 4}' font-size='{fs}' font-weight='900' fill='{fg}' text-anchor='middle' font-family='Noto Sans CJK JP'>{s}</text>")
def lab_at(a, s, dx=-60, dy=-120, bg=Rc, fg='#fff', fs=40):
    w = int(len(s) * fs * 1.02 + 44)
    return (f"<rect x='${{Math.min(Math.max(A.{a}.x+{dx},20),{940-w})}}' y='${{A.{a}.y+{dy}}}' width='{w}' height='{fs+28}' rx='16' fill='{bg}'/>"
            f"<text x='${{Math.min(Math.max(A.{a}.x+{dx},20),{940-w})+{w/2}}}' y='${{A.{a}.y+{dy}+{fs+4}}}' font-size='{fs}' font-weight='900' fill='{fg}' text-anchor='middle' font-family='Noto Sans CJK JP'>{s}</text>"
            f"<line x1='${{A.{a}.x}}' y1='${{A.{a}.y}}' x2='${{Math.min(Math.max(A.{a}.x+{dx},20),{940-w})+{w/2}}}' y2='${{A.{a}.y+{dy}+{fs+28}}}' stroke='{bg}' stroke-width='5'/>"
            f"<circle cx='${{A.{a}.x}}' cy='${{A.{a}.y}}' r='9' fill='{bg}'/>")
def ring(a, c=Yc): return f"<ellipse cx='{ax(a,'x')}' cy='${{A.{a}.y+4}}' rx='24' ry='9' fill='none' stroke='{c}' stroke-width='5'/>"
def push_arrow(i): return (f"<line x1='${{A.tip{i}.x+(A.base{i}.x-A.tip{i}.x)*0.12}}' y1='${{A.tip{i}.y+(A.base{i}.y-A.tip{i}.y)*0.12}}' "
                           f"x2='${{A.tip{i}.x+(A.base{i}.x-A.tip{i}.x)*0.62}}' y2='${{A.tip{i}.y+(A.base{i}.y-A.tip{i}.y)*0.62}}' stroke='{Yc}' stroke-width='9' stroke-linecap='round' marker-end='url(#ah)'/>")
def burst_at(a, k=1.0):
    import math
    pts = ' '.join(f"{math.cos(j/16*math.pi*2)*(38 if j%2==0 else 16)*k:.1f},{math.sin(j/16*math.pi*2)*(38 if j%2==0 else 16)*k:.1f}" for j in range(16))
    return f"<polygon transform='translate({ax(a,'x')} {ax(a,'y')})' points='{pts}' fill='{Rc}' stroke='#fff' stroke-width='4'/>"
def bubble2(s, col=BR, st=BR):
    w = int(len(s) * 46 + 70)
    return (f"<rect x='{920-w}' y='40' width='{w}' height='110' rx='55' fill='#fff' stroke='{st}' stroke-width='5'/>"
            f"<path d='M{960-w+10} 145 l-30 46 l60 -40z' fill='#fff' stroke='{st}' stroke-width='5'/><rect x='{960-w-30}' y='130' width='70' height='16' fill='#fff'/>"
            f"<text x='{920-w/2}' y='112' font-size='46' font-weight='900' fill='{col}' text-anchor='middle' font-family='Noto Sans CJK JP'>{s}</text>")
def wbox(word, sub, y=760):
    return (f"<rect x='70' y='{y}' width='820' height='160' rx='26' fill='{CR}' fill-opacity='.96'/><rect x='70' y='{y}' width='16' height='160' fill='{Yc}'/>"
            f"<text x='480' y='{y+72}' font-size='54' font-weight='900' fill='{BR}' text-anchor='middle' font-family='Noto Sans CJK JP'>{word}</text>"
            f"<text x='480' y='{y+130}' font-size='36' font-weight='700' fill='#6b5a4f' text-anchor='middle' font-family='Noto Sans CJK JP'>{sub}</text>")
def band(s, col=Yc, y=840):
    return (f"<rect x='60' y='{y}' width='840' height='92' rx='22' fill='{BR}' fill-opacity='.82'/>"
            f"<text x='480' y='{y+64}' font-size='48' font-weight='900' fill='{col}' text-anchor='middle' font-family='Noto Sans CJK JP'>{s}</text>")
def dline(x1, y1, x2, y2, c=Rc): return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{c}' stroke-width='9' stroke-dasharray='24 16' stroke-linecap='round'/>"
MOSHIKI = f"<text x='930' y='940' font-size='24' fill='#bfae9c' text-anchor='end' font-family='Noto Sans CJK JP'>模式図</text>"

LONG = {'nailLen': 1}; SHORT = {'nailLen': 0.12}
SPECS = {}   # name -> spec
def img(name, spec):
    spec = copy.deepcopy(spec); spec['overlay'] = spec.get('overlay', '') + MOSHIKI; SPECS[name] = spec
    return f"<img src='file://{OUT3}/{name}.png' style='width:960px;height:960px;display:block'>"

def sc(a, b, voice, ill, mn=3.5, pad=.5): return dict(kind='illus', cap=f"{a}<br><span class='y'>{b}</span>", voice=voice, illus=ill, min=mn, pad=pad)

V = copy.deepcopy(MN.V)
def rep(d, i, name, spec): V[d][2][i]['illus'] = img(f'{d}_{name}', spec)

# ① 爪の役割
d = '2027-01-09'
rep(d, 0, 'q', {'view': 'front', 'paw': LONG, 'overlay': bubble2('なんのため？')})
rep(d, 1, 'roles', {'view': 'side', 'paw': {'nailLen': 0.6, 'pads': True}, 'overlay':
    lab_at('tip0', 'スコップ', -40, -230, Yc, BR) + lab_at('tip2', 'スパイク', 20, 60, Yc, BR) + lab_at('tip3', 'かく', 90, -170, Yc, BR) + lab_at('pad', 'クッション', -330, 150, Yc, BR)})
rep(d, 2, 'dew', {'view': 'dew', 'paw': {'nailLen': 0.3, 'dewclaw': True}, 'overlay': lab_at('dew', '狼爪（ろうそう）', 60, -160) + band('散歩では削れない爪')})
rep(d, 3, 'puppy', {'view': 'front', 'paw': SHORT, 'overlay': band('小さい時から慣れておく')})

# ② 伸びると起こること（＋床に当たって指を押す・立ったときの目安）
d = '2027-01-12'
rep(d, 0, 'q', {'view': 'front', 'paw': LONG, 'overlay': bubble2('長い…', Rc, Rc)})
rep(d, 1, 'break', {'view': 'side', 'paw': {'nailLen': 1, 'pads': True}, 'overlay': burst_at('tip1', 1.2) + band('折れる危険が高まる', '#ff8a70')})
rep(d, 2, 'curl', {'view': 'side', 'paw': {'curl': True, 'pads': True}, 'overlay': burst_at('tip2', 1.0) + band('巻いて刺さる', '#ff8a70')})
rep(d, 4, 'pad', {'view': 'side', 'paw': {'nailLen': 1, 'pads': True}, 'overlay': wbox('歩行障害（ほこうしょうがい）', '＝うまく歩けなくなること', 740)})
push = sc('長い爪は', '歩くたびに指を押す', '長い爪は、歩くたびに、床に当たって、指を、押し返します。指が開いて、つけ根に、負担が、かかります。',
          img(f'{d}_push', {'view': 'front', 'paw': {'nailLen': 1, 'spread': 0.35, 'push': 0.4}, 'glow': 'all',
                             'overlay': ''.join(ring(f'tip{i}') + push_arrow(i) for i in range(4)) + lab_at('base3', '指のつけ根が痛い', -60, -150)}), 4.0)
check = sc('立ったとき', '爪が床に触れたら長い', '立った姿勢で、爪が、床に、触れていたら、伸びすぎの、合図です。',
           img(f'{d}_check', {'view': 'side', 'paw': {'nailLen': 1, 'pads': True}, 'overlay': ''.join(ring(f'tip{i}') for i in range(4)) + band('床に触れたら、切りどき')}), 3.5)
sn = V[d][2]; V[d] = (V[d][0], V[d][1], [sn[0], push] + sn[1:5] + [check, sn[5]])

# ③ クイック（＋伸びるとクイックも伸びる）
d = '2027-01-14'
rep(d, 0, 'blood', {'view': 'side', 'paw': {'cut': True, 'pads': True}, 'overlay': burst_at('tip1', 0.8) + bubble2('痛い！', Rc, Rc)})
rep(d, 1, 'quick', {'view': 'section', 'sec': {'nailLen': 0.7}, 'overlay': lab_at('qtip', 'クイック（血管と神経）', -200, -200, '#c94b55') + lab_at('nail', '爪', 40, 110, Yc, BR)})
rep(d, 4, 'nocut', {'view': 'section', 'sec': {'nailLen': 0.7}, 'overlay': f"<line x1='${{A.qtip.x-10}}' y1='120' x2='${{A.qtip.x-10}}' y2='700' stroke='{Rc}' stroke-width='9' stroke-dasharray='24 16'/>" + band('ここまで切らない', '#ff8a70')})
grow = sc('爪が伸びると', 'クイックも伸びる', '爪が、伸びたままだと、クイックも、一緒に、伸びてきます。だから、一度に、短くせず、少しずつ、こまめに、切ります。',
          img(f'{d}_grow', {'view': 'section', 'sec': {'nailLen': 1.0, 'quickLen': 1.0}, 'overlay': lab_at('qtip', 'クイックも伸びる', -220, -200, '#c94b55') + band('少しずつ、こまめに')}), 4.0)
sn = V[d][2]; V[d] = (V[d][0], V[d][1], sn[:5] + [grow, sn[5]])

# ④ 切り方
d = '2027-01-16'
rep(d, 1, 'flat', {'view': 'side', 'paw': {'nailLen': 1, 'pads': True}, 'overlay': f"<line x1='${{A.tip0.x-60}}' y1='${{A.pad.y+30}}' x2='${{A.tip3.x+60}}' y2='${{A.pad.y+30}}' stroke='{Rc}' stroke-width='9' stroke-dasharray='24 16'/>" + band('肉球の高さ＝切る高さ')})
rep(d, 2, 'corner', {'view': 'side', 'paw': {'cut': True, 'pads': True}, 'overlay': ''.join(f"<line x1='${{A.tip{i}.x-30}}' y1='${{A.tip{i}.y-30}}' x2='${{A.tip{i}.x+20}}' y2='${{A.tip{i}.y+20}}' stroke='{Rc}' stroke-width='7' stroke-dasharray='12 8'/>" for i in range(4)) + lab_at('tip3', '90°', 60, -150, Yc, BR, 54) + band('切った面の角を落とす')})
rep(d, 3, 'chamfer', {'view': 'side', 'paw': {'cut': True, 'pads': True}, 'overlay': wbox('面取り（めんとり）', '＝角を細かく落とすこと', 740)})
rep(d, 4, 'file', {'view': 'side', 'paw': {'cut': True, 'pads': True}, 'overlay': ''.join(ring(f'tip{i}') for i in range(4)) + band('角にヤスリ・道具はいつも消毒')})

# ⑤ 保定（足の絵の所だけ3D）
d = '2027-01-19'
rep(d, 0, 'q', {'view': 'front', 'paw': SHORT, 'overlay': bubble2('いやだ〜')})

# ⑥ 嫌がる原因
d = '2027-01-21'
rep(d, 0, 'q', {'view': 'front', 'paw': SHORT, 'overlay': bubble2('いやだ…')})
rep(d, 4, 'calm', {'view': 'front', 'paw': SHORT, 'overlay': band('爪切りに慣れたワンコから')})

# 古い2Dの絵はSVGのまま（S()で包む）
for d, (ti, short, sn) in V.items():
    for s in sn:
        if not s['illus'].startswith('<img') and not s['illus'].startswith('<svg'): s['illus'] = S(s['illus'])

if __name__ == '__main__':
    if sys.argv[1] == 'specs':
        json.dump([{'name': k, 'spec': v} for k, v in SPECS.items()], open(f'{HERE}/specs.json', 'w'), ensure_ascii=False)
        print('specs', len(SPECS))
    else:
        for d, (ti, short, sn) in V.items():
            json.dump(dict(out=f'{HERE}/video/{d}.mp4', title=ti, brand='@naohide_fujiwara', voiceName='aoyama', speed=1.15, scenes=sn), open(f'{HERE}/cfg_{d}.json', 'w'), ensure_ascii=False, indent=1)
        print('json', len(V))
