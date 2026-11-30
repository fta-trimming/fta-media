# 12/7（月）育成：毎日学んでも、前に進めない → ゴールが見えていないから。使い方: python3 make_1207.py → 2026-12-07_fta_goal.json
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.argv = [sys.argv[0], os.path.join(ROOT, 'real', '2026-11-07')]
from make_w1130 import hook, card, gift_illus, person, SRC
from make_w1123 import svg, t, D, box, arrow, bubble, HL, RD, G, Y, R, LG, GR
KW = 'ゴール'; GNAME = 'ゴールが見える表'
def flag(x, y, s=1, col=R):
    return f"<g transform='translate({x},{y}) scale({s})'><line x1='0' y1='0' x2='0' y2='170' stroke='{G}' stroke-width='10' stroke-linecap='round'/><path d='M5 5 L110 35 L5 70 Z' fill='{col}'/></g>"
road = lambda: f"<path d='M120 640 C 260 520, 640 560, 780 120' fill='none' stroke='#d8e6dc' stroke-width='70' stroke-linecap='round'/><path d='M120 640 C 260 520, 640 560, 780 120' fill='none' stroke='#fff' stroke-width='6' stroke-dasharray='26 22'/>"
s1 = svg(road() + D(130, 380, .55) + bubble(330, 40, 420, 120, 'どこまでやれば？', 46) + t(780, 110, '？', 120, GR) + t(460, 670, 'ゴールが見えないまま、毎日がんばる', 36, GR))
s2 = svg(box(60, 120, 360, 380, '#fde3de') + t(240, 200, 'ゴールなし', 48, R) + t(240, 360, '？', 150, R) + t(240, 470, '目標が立たない', 38, R)
         + arrow(450, 310, 520, 310, GR) + box(540, 120, 340, 380, '#eef5f0') + t(710, 200, 'ゴールあり', 48, LG) + flag(680, 250, 1.1, LG) + t(710, 470, '次がわかる', 38, LG))
paper = box(220, 30, 480, 620, '#fff', '#cfe0d4', 6, 20) + flag(260, 50, .55) + t(470, 120, '🏁 1頭を1人で', 44, G)
steps = ''.join(box(270, 170 + i * 110, 380, 86, '#eef5f0', r=16) + t(300, 228 + i * 110, s, 40, G, 'start') + (t(620, 230 + i * 110, '✓', 52, LG) if i < 2 else '') for i, s in enumerate(['① シャンプー', '② ドライ', '③ 足回り', '④ 顔']))
s3 = svg(paper + steps + person(110, 330, LG, .9) + person(810, 330, Y, .9) + t(110, 600, '教える人', 34, G) + t(810, 600, '新人さん', 34, G))
stairs = ''.join(box(80 + i * 170, 520 - i * 110, 170, 110 + i * 110, ['#eef5f0', '#d8e6dc', '#cfe0d4', '#bcd6c4'][i], r=8) for i in range(4))
s4 = svg(stairs + flag(700, 40, 1.0) + D(250, 300, .42) + bubble(420, 150, 240, 96, '次はここ', 42, R, '#fff', R) + arrow(520, 250, 470, 330, R, 8) + t(460, 680, '教える時間もへる・気持ちも楽に', 36, LG))
cfg = json.load(open(os.path.join(HERE, '2026-12-04_fta_w1130.json')))
cfg['out'] = 'FTA_2026-12-07_goal.mp4'
cfg['meta'] = {'kind': 'reel', 'cat': 'staff', 'head': '毎日学んでも前に進めないのは、ゴールが見えていないから。', 'gift': ['goal_kit', GNAME],
               'footage': ['reel_30s_hq.mp4', 21.8, 'ハサミで前肢を整える手元（11/7 リアルのリールの、文字が入っていない所）']}
h = hook('「毎日学んでも…」', '前に進めない', 'ゴールが見えていないから', '毎日学んでも、前に進めない。ゴールが、見えていないからです。', 'reel_30s_hq.mp4', 21.8, 124)
h['bg']['speed'] = 0.54; h['bg']['start'] = 21.75
gc = card(5, '🎁 プレゼント', GNAME, f'コメントに「{KW}」と書いてね', f'{GNAME}がほしい方は、コメントで、ごーる、と書いてね。', 'note', gift_illus('2026-12-07'), 3.6, 0.8)
cfg['scenes'] = [h,
 card(1, 'よくあること', 'どこまでやれば<br>' + RD('いいの？'), 'ゴールが見えないまま、毎日学ぶ',
      '新人さんは、どこまでできればいいのか分からないまま、毎日がんばっています。', 'table', s1),
 card(2, 'なぜ？', 'ゴールが無いと<br>' + HL('目標が立たない'), 'だから、なかなか前に進めない',
      'ゴールが見えないと、次の目標が立てられません。だから、なかなか前に進めません。', 'note', s2),
 card(3, 'こうする', 'ゴールを<br>' + HL('紙に書いて') + 'みんなで見る', '教える人も新人さんも、同じ紙',
      'できるようになることを、順番に紙に書きます。教える人も新人さんも、同じ紙を見ます。', 'note', s3),
 card(4, 'すると', '「次はここ」が<br>' + HL('すぐ分かる'), '教える時間もへり、新人さんも楽に',
      '次にやることが、すぐ分かります。教える時間もへって、新人さんの気持ちも楽になります。', 'clock', s4),
 gc]
json.dump(cfg, open(os.path.join(HERE, '2026-12-07_fta_goal.json'), 'w'), ensure_ascii=False, indent=1)
print('ok', [s.get('voice') for s in cfg['scenes']])
