# 爪のケア（全6回）の絵の部品。12/23 藤原さんの資料「爪切りr5.2.2.pptx」から。カット中心の色（濃い茶・黄色・クリーム）だけ。緑は使わない。
from ill import *
OK = '#a8740a'      # ○ の色（濃い黄色）
NAIL = '#f4efe6'; NAILST = '#b8ad9a'; PAD = '#4a3b36'; QUICK = '#e8737a'; QST = '#c94b55'; BONE = '#e6e6ea'

def panels2(a, b, ta, tb, hh=560):
    return box(20, 40, 415, hh, '#fff1ee', R, 6) + box(465, 40, 415, hh, '#fff7dc', Y, 6) + t(227, 110, '✕ ' + ta, 40, R) + t(672, 110, '○ ' + tb, 40, OK) + a + b

def wordbox(y, word, sub, fs=54):
    return box(90, y, 720, 150, '#fff7dc', Y, 6) + t(450, y + 68, word, fs) + t(450, y + 126, sub, 36, GR)

def paw(x, y, k=1, claw='ok', label=None):
    """横から見たワンコの足先。claw = ok（ちょうど）/ long（長い）/ curl（巻いて肉球へ）/ cut（切り口あり）"""
    s = f"<g transform='translate({x} {y}) scale({k})'>"
    s += f"<path d='M-150 -330 L40 -330 L60 -60 Q70 10 20 40 L-170 40 Q-200 0 -180 -80z' fill='{FUR}'/>"
    s += fluff(-60, -20, 120, 30, 36, 10, FUR) + ''.join(f"<path d='M{-150+i*60} 30 q30 -40 60 0' fill='none' stroke='{FUR2}' stroke-width='6' stroke-linecap='round'/>" for i in range(3))
    s += f"<ellipse cx='-70' cy='52' rx='110' ry='30' fill='{PAD}'/>"
    if claw == 'ok':
        s += f"<path d='M20 0 Q95 -5 120 50 Q90 30 30 40z' fill='{NAIL}' stroke='{NAILST}' stroke-width='5'/>"
    elif claw == 'cut':
        s += f"<path d='M20 0 Q70 -2 88 22 L84 44 Q60 36 30 40z' fill='{NAIL}' stroke='{NAILST}' stroke-width='5'/>"
    elif claw == 'long':
        s += f"<path d='M20 0 Q150 -10 200 90 Q150 50 30 40z' fill='{NAIL}' stroke='{NAILST}' stroke-width='5'/>"
    elif claw == 'curl':
        s += f"<path d='M20 0 Q170 -20 190 70 Q195 140 110 120 Q160 100 150 70 Q130 30 30 40z' fill='{NAIL}' stroke='{NAILST}' stroke-width='5'/>"
    s += line(-260, 90, 260, 90, '#9b8b78', 8)  # 地面
    s += "</g>"
    if label:
        s += t(x, y + 170 * k, label, 40)
    return s

def cross(x, y, k=1, labels=True):
    """爪の断面（藤原さんの資料 6枚目の内容）：爪・クイック（血管と神経）・末節骨・肉球"""
    s = f"<g transform='translate({x} {y}) scale({k})'>"
    s += "<path d='M20 170 C120 120 250 120 330 170 L345 330 C250 380 120 380 20 350 Z' fill='#f3e3d3' stroke='#d9bfa6' stroke-width='4'/>"
    s += f"<ellipse cx='170' cy='390' rx='150' ry='55' fill='{PAD}'/>"
    s += f"<path d='M300 150 C470 120 640 170 760 300 C830 380 860 470 850 560 C820 470 760 400 690 370 C600 330 470 320 330 330 Z' fill='{NAIL}' stroke='{NAILST}' stroke-width='5'/>"
    s += f"<path d='M150 215 C240 200 330 205 410 225 C450 238 470 250 470 262 C460 275 420 285 360 290 C280 295 210 292 150 285 Z' fill='{BONE}' stroke='#a7a7b0' stroke-width='4'/>"
    s += f"<path d='M330 200 C450 190 560 215 630 280 C655 305 662 330 648 340 C600 325 520 312 440 305 C390 300 350 298 330 296 Z' fill='{QUICK}' stroke='{QST}' stroke-width='4'/>"
    s += "<path d='M345 230 C450 225 540 245 620 300' stroke='#9c1f2e' stroke-width='5' fill='none' stroke-linecap='round'/>"
    s += "<path d='M345 262 C450 262 540 280 625 318' stroke='#f6d77a' stroke-width='4' fill='none' stroke-dasharray='10 8' stroke-linecap='round'/>"
    if labels:
        s += line(560, 255, 610, 90, QST, 4) + f"<circle cx='560' cy='255' r='8' fill='{QST}'/>" + t(640, 70, 'クイック', 44, QST) + t(640, 118, '（血管と神経）', 32, QST)
        s += line(790, 380, 820, 250, '#8a7f6c', 4) + f"<circle cx='790' cy='380' r='8' fill='#8a7f6c'/>" + t(820, 230, '爪', 44, GR)
        s += line(260, 250, 230, 480, '#7d7d88', 4) + f"<circle cx='260' cy='250' r='8' fill='#7d7d88'/>" + t(200, 530, '末節骨', 44, GR)
    return s + "</g>"

def clipper(x, y, rot=0, k=1):
    """ギロチンタイプの爪切り"""
    return (f"<g transform='translate({x} {y}) rotate({rot}) scale({k})'>"
            f"<path d='M0 0 L180 -40 L190 -20 L10 25z' fill='#b9c2ca' stroke='{INK}' stroke-width='5'/>"
            f"<path d='M0 25 L180 70 L170 90 L-5 45z' fill='#8f9aa5' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='-30' cy='28' r='46' fill='none' stroke='{INK}' stroke-width='12'/><circle cx='-30' cy='28' r='18' fill='{Y}'/></g>")

def file_bar(x, y, rot=0, k=1):
    return f"<g transform='translate({x} {y}) rotate({rot}) scale({k})'>" + box(0, 0, 300, 44, '#b39a7c', INK, 5, 22) + box(220, 0, 80, 44, '#fff', INK, 5, 22) + ''.join(line(20 + i * 18, 8, 30 + i * 18, 36, '#8d7458', 4) for i in range(11)) + "</g>"

def calendar(x, y, k=1, mark=True):
    s = f"<g transform='translate({x} {y}) scale({k})'>" + box(0, 0, 300, 280, '#fff', INK, 6, 18) + box(0, 0, 300, 70, R, 'none', 0, 18) + box(0, 50, 300, 20, R)
    for r in range(4):
        for c in range(5):
            s += box(22 + c * 54, 92 + r * 46, 40, 34, '#f3ede3', 'none', 0, 6)
    if mark:
        s += f"<circle cx='42' cy='109' r='28' fill='none' stroke='{OK}' stroke-width='8'/>"
    return s + t(150, 50, '1ヶ月', 40, '#fff') + "</g>"

def hand_hold(x, y, k=1):
    """手で足先を握る（指3本で支える）"""
    return f"<g transform='translate({x} {y}) scale({k})'>" + box(-130, -40, 260, 80, HAND, '#b07a55', 5, 40) + ''.join(box(-120 + i * 62, 20, 54, 90, HAND, '#b07a55', 5, 26) for i in range(4)) + "</g>"

def dog_side(x, y, k=1, navel=True):
    """横から見たワンコ（重心＝おへその位置に印）"""
    s = f"<g transform='translate({x} {y}) scale({k})'>"
    s += fluff(0, 0, 170, 70, 52, 14, FUR) + f"<ellipse cx='0' cy='0' rx='190' ry='95' fill='{FUR}'/>"
    s += fluff(230, -110, 60, 55, 40, 10, FUR) + f"<circle cx='230' cy='-110' r='78' fill='{FUR}'/>" + f"<ellipse cx='300' cy='-90' rx='48' ry='34' fill='{SKIN}'/><circle cx='340' cy='-100' r='14' fill='{INK}'/><circle cx='250' cy='-130' r='12' fill='{INK}'/>"
    s += f"<rect x='175' y='-150' width='56' height='130' rx='28' fill='{DARK}'/>"
    for lx in (-140, -80, 90, 150):
        s += box(lx - 26, 40, 52, 150, FUR, 'none', 0, 24) + f"<ellipse cx='{lx}' cy='192' rx='34' ry='14' fill='{FUR2}'/>"
    s += fluff(-215, -40, 20, 20, 26, 6, FUR2)
    if navel:
        s += f"<circle cx='10' cy='60' r='26' fill='{Y}' stroke='{INK}' stroke-width='5'/>"
    return s + "</g>"

def tile(x, y, w, h, title, inner):
    return box(x, y, w, h, '#fff', '#c9a86a', 5, 18) + inner + t(x + w / 2, y + h - 26, title, 38)
