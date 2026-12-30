# 爪のケア（全6回）全画面の3Dアニメ版（12/27 藤原さん「参考動画の様に動きがある様に」「イラストも参考動画と同じように」）
# 文と声は make_nail.py（藤原さんの資料）のまま。全画面の3Dの足が動き、上に字幕（白＋黄色）。
# 使い方: python3 build_fs.py tts → node arender.js（2つ並べて） → python3 build_fs.py anchors → python3 build_fs.py make
import json, os, sys, subprocess, copy, glob
sys.path.insert(0, '/home/claude/fta-media/tools/zagaku')
import make_nail as MN
from nail_ill import *
HERE = os.path.dirname(os.path.abspath(__file__)); FPS = 15
TTS = '/home/claude/fta-media/tools/voicevox/tts_voices.py'
Yc = '#f6d77a'; Rc = '#e0412f'; CR = '#f3ede3'; BR = '#231a17'

def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout)

# ---- 2Dの重ね（1080×1920の座標。A は3Dから取った点） ----
def jx(a, k, add=0): return '${A.%s.%s+%s}' % (a, k, add)
def lab_at(a, s, dx=-80, dy=-170, bg=Rc, fg='#fff', fs=50):
    w = int(len(s) * fs * 1.02 + 54); X = f'Math.min(Math.max(A.{a}.x+{dx},30),{1050-w})'
    return (f"<line x1='${{A.{a}.x}}' y1='${{A.{a}.y}}' x2='${{{X}+{w/2}}}' y2='${{A.{a}.y+{dy}+{fs+30}}}' stroke='{bg}' stroke-width='6'/><circle cx='${{A.{a}.x}}' cy='${{A.{a}.y}}' r='11' fill='{bg}'/>"
            f"<rect x='${{{X}}}' y='${{A.{a}.y+{dy}}}' width='{w}' height='{fs+30}' rx='18' fill='{bg}'/>"
            f"<text x='${{{X}+{w/2}}}' y='${{A.{a}.y+{dy}+{fs+4}}}' font-size='{fs}' font-weight='900' fill='{fg}' text-anchor='middle'>{s}</text>")
def burst_at(a, k=1.3):
    import math
    pts = ' '.join(f"{math.cos(j/16*math.pi*2)*(40 if j%2==0 else 17)*k:.1f},{math.sin(j/16*math.pi*2)*(40 if j%2==0 else 17)*k:.1f}" for j in range(16))
    return f"<polygon transform='translate(${{A.{a}.x}} ${{A.{a}.y}})' points='{pts}' fill='{Rc}' stroke='#fff' stroke-width='4'/>"
def band(s, col=Yc, y=1500):
    return (f"<rect x='70' y='{y}' width='940' height='110' rx='26' fill='{BR}' fill-opacity='.85'/>"
            f"<text x='540' y='{y+75}' font-size='56' font-weight='900' fill='{col}' text-anchor='middle'>{s}</text>")
def wbox(word, sub, y=1440):
    return (f"<rect x='70' y='{y}' width='940' height='190' rx='28' fill='{CR}' fill-opacity='.96'/><rect x='70' y='{y}' width='18' height='190' fill='{Yc}'/>"
            f"<text x='540' y='{y+86}' font-size='60' font-weight='900' fill='{BR}' text-anchor='middle'>{word}</text>"
            f"<text x='540' y='{y+152}' font-size='40' font-weight='700' fill='#6b5a4f' text-anchor='middle'>{sub}</text>")
def card(svg_inner):  # 前の絵（900の座標）を、クリーム色の札に入れて真ん中に
    return (f"<rect x='90' y='620' width='900' height='900' rx='40' fill='#fffdf8' stroke='#e2d3bd' stroke-width='4'/>"
            f"<svg x='120' y='650' width='840' height='840' viewBox='0 0 900 900'>{svg_inner}</svg>")
def dline_x(a, y1=560, y2=1480): return f"<line x1='${{A.{a}.x-12}}' y1='{y1}' x2='${{A.{a}.x-12}}' y2='{y2}' stroke='{Rc}' stroke-width='10' stroke-dasharray='28 18'/>"
def rings(n=4): return ''

# ---- 場面 ----
# s(spec, overlay, at): at = 重ねを出し始める割合
def sc(cap, voice, spec, ov='', at=0.55, mn=3.5):
    a, b = cap
    return dict(a=a, b=b, voice=voice, spec=spec, ov=ov, at=at, min=mn)
SHORT = {'nailLen': 0.12}; LONG = {'nailLen': 1}
def bg_orbit(view='front', paw=SHORT):  # 札の後ろの足（動かない1枚。札の場面は描く時間を省く）
    return dict(view=view, from_=paw, still=True)
def S(spec):  # from_ → from
    s = copy.deepcopy(spec)
    if 'from_' in s: s['from'] = s.pop('from_')
    return s

old = {d: v[2] for d, v in MN.V.items()}  # 前の版の場面（文・声・絵）
def C(d, i): return (old[d][i]['cap'].split('<br>')[0], old[d][i]['cap'].split("'y'>")[1].replace('</span>', ''))
def VO(d, i): return old[d][i]['voice']
def ILL(d, i): return old[d][i]['illus'].replace("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 900 900'>", '').replace('</svg>', '')

V = {}
d = '2027-01-09'
V[d] = ('爪のケア①', [
 sc(C(d,0), VO(d,0), S(dict(view='front', from_={'nailLen': 0.15}, to={'nailLen': 1}, k=[0.1, 0.8], camA={'p': [3.4, 2.2, 12.5]}, camB={'p': [2.0, 1.2, 9.0]}))),
 sc(C(d,1), VO(d,1), S(dict(view='side', from_={'nailLen': 0.6, 'pads': True}, camA={'p': [7.6, 1.6, 7.2]}, camB={'p': [5.8, 1.1, 5.4]})),
    lab_at('tip0', 'スコップ', -60, -330, Yc, BR) + lab_at('tip2', 'スパイク', 40, 120, Yc, BR) + lab_at('tip3', 'かく', 120, -260, Yc, BR) + lab_at('pad', 'クッション', -380, 220, Yc, BR), 0.3),
 sc(C(d,2), VO(d,2), S(dict(view='dew', from_={'nailLen': 0.3, 'dewclaw': True}, camA={'p': [-8.5, 2.2, 5.0]}, camB={'p': [-6.2, 1.6, 3.4]})), lab_at('dew', '狼爪（ろうそう）', 60, -220) + band('散歩では削れない爪'), 0.35),
 sc(C(d,3), VO(d,3), S(dict(view='front', from_=SHORT, camA={'p': [-1.5, 1.4, 10.5]}, camB={'p': [2.4, 1.3, 9.5]})), band('小さい時から慣れておく'), 0.4),
 sc(C(d,4), VO(d,4), S(bg_orbit()), card(ILL(d,4)), 0.0),
 sc(C(d,5), VO(d,5), S(bg_orbit()), card(ILL(d,5)), 0.0, 3.0)])

d = '2027-01-12'
V[d] = ('爪のケア②', [
 sc(C(d,0), VO(d,0), S(dict(view='front', from_={'nailLen': 0.15}, to={'nailLen': 1}, k=[0.05, 0.75], camA={'p': [3.0, 2.0, 12.0]}, camB={'p': [2.0, 1.2, 9.4]}))),
 sc(('長い爪は', '歩くたびに指を押す'), '長い爪は、歩くたびに、床に当たって、指を、押し返します。指が開いて、つけ根に、負担が、かかります。',
    S(dict(view='frontLow', from_=LONG, push=2, glow=[1, 1], rings=True, camA={'p': [2.4, 0.8, 7.6]}, camB={'p': [1.2, 0.5, 6.2]})), lab_at('base3', '指のつけ根が痛い', -80, -260), 0.5, 4.5),
 sc(C(d,1), VO(d,1), dict(view='side', camA={'p': [5.6, 1.2, 6.0], 'l': [-0.1, 0.45, 0.8]}, camB={'p': [4.2, 0.9, 4.8], 'l': [-0.15, 0.4, 0.9]},
    keys=[[0, {'nailLen': 0.5, 'pads': True, 'breakIdx': 1, 'breakT': 0}], [0.3, {'nailLen': 1, 'pads': True, 'breakIdx': 1, 'breakT': 0}], [0.45, {'nailLen': 1, 'pads': True, 'breakIdx': 1, 'breakT': 0.25}], [0.8, {'nailLen': 1, 'pads': True, 'breakIdx': 1, 'breakT': 1}], [1, {'nailLen': 1, 'pads': True, 'breakIdx': 1, 'breakT': 1}]]),
    burst_at('brk', 1.0) + lab_at('brk', '折れた！', -40, -260) + band('長い爪は、折れやすい', '#ff8a70'), 0.5),
 sc(C(d,2), VO(d,2), dict(view='sole', sole=True, camA={'p': [4.8, 3.1, 8.2]}, camB={'p': [3.4, 2.7, 6.6]}, keys=[[0, {'nailLen': 0.3, 'curlMix': 0, 'pads': True, 'padRed': 0}], [0.35, {'nailLen': 1, 'curlMix': 0, 'pads': True, 'padRed': 0}], [0.75, {'nailLen': 1, 'curlMix': 1, 'pads': True, 'padRed': 0}], [0.88, {'nailLen': 1, 'curlMix': 1, 'pads': True, 'padRed': 1}], [1, {'nailLen': 1, 'curlMix': 1, 'pads': True, 'padRed': 1}]]),
    lab_at('tpad2', '肉球に刺さる', 40, 230) + band('伸びて巻いて、肉球に刺さる', '#ff8a70', 1560), 0.8),
 sc(C(d,3), VO(d,3), S(bg_orbit('front', LONG)), card(ILL(d,3)), 0.0),
 sc(C(d,4), VO(d,4), dict(view='sole', sole=True, camA={'p': [3.6, 2.9, 7.6]}, camB={'p': [4.6, 3.0, 7.0]}, keys=[[0, {'nailLen': 1, 'pads': True, 'padDeform': 0, 'padRed': 0}], [0.15, {'nailLen': 1, 'pads': True, 'padDeform': 0, 'padRed': 0}], [0.75, {'nailLen': 1, 'pads': True, 'padDeform': 1, 'padRed': 0.7}], [1, {'nailLen': 1, 'pads': True, 'padDeform': 1, 'padRed': 0.7}]]),
    lab_at('mpad', '肉球が変形', 160, -40) + wbox('歩行障害（ほこうしょうがい）', '＝うまく歩けなくなること', 1520), 0.78),
 sc(('立ったとき', '爪が床に触れたら長い'), '立った姿勢で、爪が、床に、触れていたら、伸びすぎの、合図です。',
    S(dict(view='side', from_={'nailLen': 0.25, 'pads': True}, to={'nailLen': 1, 'pads': True}, k=[0.05, 0.55], rings=[0.55, 0.7])), band('床に触れたら、切りどき'), 0.6),
 sc(C(d,5), VO(d,5), S(bg_orbit()), card(ILL(d,5)), 0.0, 3.0)])

d = '2027-01-14'
V[d] = ('爪のケア③', [
 sc(C(d,0), VO(d,0), S(dict(view='side', from_={'nailLen': 0.35, 'pads': True}, to={'cut': True, 'pads': True}, k=[0.35, 0.4])), burst_at('tip1', 0.9), 0.45),
 sc(C(d,1), VO(d,1), S(dict(view='section', from_={'nailLen': 0.7}, camA={'p': [9.0, 1.6, 3.8]}, camB={'p': [6.6, 1.1, 1.6]})), lab_at('qtip', 'クイック（血管と神経）', -260, -300, '#c94b55') + lab_at('nail', '爪', 40, 160, Yc, BR), 0.35),
 sc(C(d,2), VO(d,2), S(bg_orbit()), card(ILL(d,2)), 0.0),
 sc(C(d,3), VO(d,3), S(bg_orbit()), card(ILL(d,3)), 0.0),
 sc(C(d,4), 'クイックを、切ってしまうと、激痛と、出血を、ともないます。どこまで、あるのかを、知ってから、切ります。', S(dict(view='section', from_={'nailLen': 0.7})), dline_x('qtip') + band('ここまで切らない', '#ff8a70'), 0.35),
 sc(('伸びるのは爪', '血管は伸びない'), '伸びるのは、爪だけです。クイックは、基本的に、伸びないと、考えます。だから、血管の、手前まで、少しずつ、こまめに、切ります。',
    S(dict(view='section', from_={'nailLen': 0.3}, to={'nailLen': 0.72}, k=[0.05, 0.6])), lab_at('qtip', 'クイックはそのまま', -330, -300, '#c94b55') + band('少しずつ、こまめに'), 0.5, 4.0),
 sc(C(d,5), VO(d,5), S(bg_orbit()), card(ILL(d,5)), 0.0, 3.0)])

d = '2027-01-16'
V[d] = ('爪のケア④', [
 sc(C(d,0), VO(d,0), S(bg_orbit('front', LONG)), card(ILL(d,0)), 0.0),
 sc(C(d,1), VO(d,1), S(dict(view='side', from_={'nailLen': 1, 'pads': True}, to={'cut': True, 'pads': True}, k=[0.62, 0.66])),
    "<line x1='${A.tip0.x-90}' y1='${A.pad.y+40}' x2='${A.tip3.x+90}' y2='${A.pad.y+40}' stroke='#e0412f' stroke-width='10' stroke-dasharray='28 18'/>" + band('肉球の高さ＝切る高さ'), 0.15),
 sc(C(d,2), VO(d,2), S(dict(view='close', from_={'cut': True, 'pads': True}, cam='side', camA={'p': [6.0, 1.0, 5.6]}, camB={'p': [4.6, 0.8, 4.2]})), lab_at('tip3', '90°', 80, -220, Yc, BR, 66) + band('切った面の角を落とす'), 0.35),
 sc(C(d,3), VO(d,3), S(dict(view='side', from_={'cut': True, 'pads': True})), wbox('面取り（めんとり）', '＝角を細かく落とすこと'), 0.35),
 sc(C(d,4), VO(d,4), S(dict(view='side', from_={'cut': True, 'pads': True}, camA={'p': [7.2, 1.4, 6.8]}, camB={'p': [5.2, 0.9, 4.8]})), card(ILL(d,4)), 0.45),
 sc(C(d,5), VO(d,5), S(bg_orbit()), card(ILL(d,5)), 0.0, 3.0)])

d = '2027-01-19'
H0 = {'nailLen': 0.12}
def HK(*ks): return [[t, dict(H0, **p)] for t, p in ks]
V[d] = ('爪のケア⑤', [
 sc(C(d,0), VO(d,0), dict(view='hold', hand=True, camA={'p': [-6.6, 2.2, 10.4]}, camB={'p': [-5.4, 1.9, 9.0]},
    keys=HK((0, {'grip': 0, 'handIn': 0, 'lift': 0, 'wiggle': 0}), (0.25, {'grip': 0, 'handIn': 1, 'lift': 0, 'wiggle': 0}), (0.4, {'grip': 0.6, 'handIn': 1, 'lift': 0.15, 'wiggle': 0.06}), (0.8, {'grip': 0.6, 'handIn': 1, 'lift': 0.15, 'wiggle': 0.06}), (1, {'grip': 0.3, 'handIn': 1, 'lift': 0.05, 'wiggle': 0.03}))), '', 0.9),
 sc(C(d,1), '保定、つまり、体を支えて、動かないようにすること。基本は重心。重心は、おへそです。向きを変えるときは、お腹のあたりか、股のあいだを、支えます。', dict(view='dog', camA={'p': [3.0, 3.6, 19.0]}, camB={'p': [1.2, 3.2, 17.5]},
    keys=[[0, {'grip': 0, 'handIn': 0, 'lift': 0, 'navel': 0, 'turn': 0}], [0.25, {'grip': 0, 'handIn': 0, 'lift': 0, 'navel': 1, 'turn': 0}], [0.45, {'grip': 0, 'handIn': 1, 'lift': 0, 'navel': 1, 'turn': 0}],
          [0.62, {'grip': 0, 'handIn': 1, 'lift': 0.3, 'navel': 1, 'turn': 0}], [0.88, {'grip': 0, 'handIn': 1, 'lift': 0.3, 'navel': 1, 'turn': 0.55}], [1, {'grip': 0, 'handIn': 1, 'lift': 0.3, 'navel': 1, 'turn': 0.55}]]),
    lab_at('navel', 'おへそ＝重心', -120, 330, Yc, BR) + band('向きを変えるときは、お腹を支える', Yc, 1580), 0.3),
 sc(C(d,2), VO(d,2), dict(view='hold', hand=True, camA={'p': [-6.4, 2.2, 10.0]}, camB={'p': [-5.2, 1.9, 8.8]},
    keys=HK((0, {'grip': 0, 'handIn': 0, 'lift': 0}), (0.15, {'grip': 0, 'handIn': 1, 'lift': 0}), (0.3, {'grip': 1, 'handIn': 1, 'lift': 0}), (0.48, {'grip': 1, 'handIn': 1, 'lift': 0.65}), (0.6, {'grip': 1, 'handIn': 1, 'lift': 0.65}), (0.78, {'grip': 1, 'handIn': 1, 'lift': 0}), (0.9, {'grip': 0, 'handIn': 1, 'lift': 0}), (1, {'grip': 0, 'handIn': 0.6, 'lift': 0}))),
    band('握ってから上げる・着いてから離す'), 0.3),
 sc(C(d,3), VO(d,3), dict(view='dog', dogHand='leg', camA={'p': [12.0, 3.4, 5.5], 'l': [0.2, 1.6, 0.4]}, camB={'p': [11.0, 3.1, 4.6], 'l': [0.2, 1.6, 0.4]},
    keys=[[0, {'grip': 0.3, 'handIn': 0, 'legOut': 0, 'roll': 0}], [0.15, {'grip': 0.3, 'handIn': 1, 'legOut': 0, 'roll': 0}], [0.5, {'grip': 0.3, 'handIn': 1, 'legOut': 0.8, 'roll': 0.24}],
          [0.62, {'grip': 0.3, 'handIn': 1, 'legOut': 0.8, 'roll': 0.24}], [0.9, {'grip': 0.3, 'handIn': 1, 'legOut': 0.06, 'roll': 0}], [1, {'grip': 0.3, 'handIn': 1, 'legOut': 0.06, 'roll': 0}]]),
    [(band('離しすぎると、重心がくずれる', '#ff8a70', 1580), 0.35, 0.68), (band('胴体の近くで持つ', Yc, 1580), 0.78)], 0.35),
 sc(C(d,4), '関節を、押さえると、安定します。前肢は、ひじ。後肢は、大腿や、ひせつを、押さえます。', dict(view='dog', dogHand='joint', camA={'p': [2.0, 3.0, 15.5]}, camB={'p': [0.6, 2.8, 14.5]},
    keys=[[0, {'grip': 0.25, 'handIn': 0, 'hx': 0.85, 'hy': 1.5, 'hz': 0.42, 'ring': 0}], [0.2, {'grip': 0.25, 'handIn': 0, 'hx': 0.85, 'hy': 1.5, 'hz': 0.42, 'ring': 1}],
          [0.32, {'grip': 0.25, 'handIn': 1, 'hx': 0.85, 'hy': 1.5, 'hz': 0.42, 'ring': 1}], [0.46, {'grip': 0.25, 'handIn': 1, 'hx': 0.85, 'hy': 1.5, 'hz': 0.42, 'ring': 1}],
          [0.5, {'grip': 0.25, 'handIn': 0, 'hx': 0.85, 'hy': 1.5, 'hz': 0.42, 'ring': 0}], [0.51, {'grip': 0.25, 'handIn': 0, 'hx': -0.85, 'hy': 1.9, 'hz': 0.5, 'ring': 0}],
          [0.6, {'grip': 0.25, 'handIn': 1, 'hx': -0.85, 'hy': 1.9, 'hz': 0.5, 'ring': 1}], [0.7, {'grip': 0.25, 'handIn': 1, 'hx': -0.85, 'hy': 1.9, 'hz': 0.5, 'ring': 1}],
          [0.74, {'grip': 0.25, 'handIn': 0, 'hx': -0.85, 'hy': 1.9, 'hz': 0.5, 'ring': 0}], [0.75, {'grip': 0.25, 'handIn': 0, 'hx': -1.05, 'hy': 0.8, 'hz': 0.42, 'ring': 0}],
          [0.85, {'grip': 0.25, 'handIn': 1, 'hx': -1.05, 'hy': 0.8, 'hz': 0.42, 'ring': 1}], [1, {'grip': 0.25, 'handIn': 1, 'hx': -1.05, 'hy': 0.8, 'hz': 0.42, 'ring': 1}]]),
    [(lab_at('elbow', '肘（ひじ）', 60, -300, Yc, BR), 0.25, 0.5), (lab_at('thigh', '大腿（だいたい）', -120, -330, Yc, BR), 0.55, 0.74), (lab_at('hock', '飛節（ひせつ）', -60, 260, Yc, BR), 0.8)], 0.25),
 sc(('嫌がったら', 'ひと呼吸おく'), '嫌がったら、押さえる、ちからかげんを、ゆるめたり、離したりして、気持ちを、リセットしてから、また押さえます。ずっと押さえっぱなしだと、さらに嫌がることもあります。ひと呼吸おいてからやると、スムーズにいくこともあります。',
    dict(view='hold', hand=True, camA={'p': [-6.4, 2.2, 10.0]}, camB={'p': [-5.4, 2.0, 9.0]},
    keys=HK((0, {'grip': 1, 'handIn': 1, 'lift': 0.2, 'wiggle': 0.08}), (0.28, {'grip': 1, 'handIn': 1, 'lift': 0.2, 'wiggle': 0.08}), (0.4, {'grip': 0, 'handIn': 0.45, 'lift': 0, 'wiggle': 0.03}),
            (0.6, {'grip': 0, 'handIn': 0.45, 'lift': 0, 'wiggle': 0}), (0.78, {'grip': 0, 'handIn': 1, 'lift': 0, 'wiggle': 0}), (0.88, {'grip': 1, 'handIn': 1, 'lift': 0.15, 'wiggle': 0}), (1, {'grip': 1, 'handIn': 1, 'lift': 0.15, 'wiggle': 0}))),
    [(band('嫌がったら、力加減をゆるめる', '#ff8a70', 1580), 0.3, 0.6), (band('ひと呼吸おいて、また押さえる', Yc, 1580), 0.65)], 0.3, 4.0),
 sc(C(d,6), VO(d,6), S(bg_orbit()), card(ILL(d,6)), 0.0, 3.0)])

d = '2027-01-21'
V[d] = ('爪のケア⑥', [sc(C(d,0), VO(d,0), S(dict(view='front', from_=SHORT, camA={'p': [3.0, 1.6, 11.0]}, camB={'p': [1.2, 1.2, 9.0]})), '', 0.9),
 sc(C(d,1), VO(d,1), S(bg_orbit()), card(ILL(d,1)), 0.0), sc(C(d,2), VO(d,2), S(bg_orbit()), card(ILL(d,2)), 0.0), sc(('押さえる', '力加減に注意'), '爪切りに、気を取られると、押さえる力が、強くなりがちです。押さえる、ちからかげんと、重心が、ずれていないかを、意識します。', S(bg_orbit()), card(ILL(d,3).replace('力が入っていないか、意識する','押さえる力加減を、意識する')), 0.0),
 sc(C(d,4), VO(d,4), S(dict(view='front', from_=SHORT, camA={'p': [-1.5, 1.4, 10.5]}, camB={'p': [2.4, 1.3, 9.5]})), band('爪切りに慣れたワンコから'), 0.4),
 sc(C(d,5), VO(d,5), S(bg_orbit()), card(ILL(d,5)), 0.0), sc(C(d,6), VO(d,6), S(bg_orbit()), card(ILL(d,6)), 0.0, 3.0)])

TITLE = {d: MN.V[d][0] for d in MN.V}
def wav(d, i): return f'{HERE}/aud/{d}_{i}.wav'

if __name__ == '__main__':
    cmd = sys.argv[1]; only = sys.argv[2:] or list(V)
    if cmd == 'tts':
        os.makedirs(f'{HERE}/aud', exist_ok=True); jobs = []
        for d in only:
            for i, s in enumerate(V[d][1]):
                if not os.path.exists(wav(d, i)): subprocess.run(['python3', TTS, s['voice'], wav(d, i), '1.15', 'aoyama'], check=True)
                s['dur'] = max(s['min'], dur(wav(d, i)) + 0.5)
                if s['spec'].get('still'):
                    jobs.append({'name': f'still_{s["spec"]["view"]}_{s["spec"]["from"].get("nailLen")}', 'secs': 0.07, 'spec': s['spec']})
                else:
                    jobs.append({'name': f'{d}_{i}', 'secs': round(s['dur'], 3), 'spec': s['spec']})
        u = {}
        for j in jobs: u[j['name']] = j
        jobs = list(u.values())
        # 2つに分ける（長さが同じくらいになるように）
        jobs.sort(key=lambda j: -j['secs']); A, B = [], []
        for j in jobs: (A if sum(x['secs'] for x in A) <= sum(x['secs'] for x in B) else B).append(j)
        json.dump(A, open(f'{HERE}/jobsA.json', 'w'), ensure_ascii=False); json.dump(B, open(f'{HERE}/jobsB.json', 'w'), ensure_ascii=False)
        print('total sec', round(sum(j['secs'] for j in jobs), 1), 'frames', int(sum(j['secs'] for j in jobs) * FPS))
    elif cmd == 'make':
        import build_make; build_make.run(V, TITLE, only, HERE, FPS, wav)
