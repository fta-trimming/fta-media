# 12/24 藤原さんのネタ「改善を繰り返さないと止まる／できたで終わったらそこで終わり／PDCAつまり継続的改善」を小学生でも分かるように。
# 1/4 の週の経営の日に出す（ネタ帳 ideas/2026-12-24_pdca）。使い方: python3 make_pdca.py <素材フォルダ（src.mov）> → python3 build_fta.py pdca_fta
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from make_w1214 import giftcard, word
from make_w1130 import hook, card, svg, t, box, bubble, person, B, HL, RD, G, Y, R, LG, GR, arrow
DATE = '2027-01-pdca'
def rope_kid(cx, cy, s=1.0, col=LG):
    return person(cx, cy, col, s) + f"<path d='M {cx-110*s} {cy+40*s} Q {cx} {cy+260*s} {cx+110*s} {cy+40*s}' fill='none' stroke='{R}' stroke-width='8' stroke-linecap='round'/>"
def loop(hi=None):
    pts = [(460, 120, '① やる'), (760, 340, '② 見る'), (460, 560, '③ 考える'), (160, 340, '④ 次へ')]
    out = ''
    for i, (x, y, s) in enumerate(pts):
        on = (hi is None) or (i == hi)
        out += box(x - 130, y - 60, 260, 120, '#fff7dc' if on else '#eef5f0', LG if on else 'none', 5 if on else 0) + t(x, y + 18, s, 46, R if (hi is not None and i == hi) else G)
    out += arrow(600, 160, 700, 270, LG, 8) + arrow(700, 420, 600, 520, LG, 8) + arrow(320, 520, 220, 420, LG, 8) + arrow(220, 270, 320, 160, LG, 8)
    return out
S = [
 hook('「できた！」で終わってない？', 'そこで止まる', '改善はぐるぐる回す', 'できた、で終わっていませんか。そこで、止まります。', 'src.mov', 89.5, 128),
 card(1, 'たとえば', 'なわとび20回<br>' + RD('そこでやめたら？'), 'ずっと20回のまま',
      'なわとびで、20回とべた。そこでやめたら、ずっと20回のままです。', 'clock',
      svg(rope_kid(300, 260, 1.3) + box(560, 180, 300, 200, '#fff7dc', LG, 5) + t(710, 300, '20回', 72, R) + t(460, 640, 'やめたら、ずっと20回', 46, R))),
 card(2, 'まず', 'とべても とべなくても<br>' + HL('今の回数を見る'), 'できた日も、できなかった日も',
      'とべても、とべなくても、まず、今の回数を見ます。', 'note',
      svg(''.join(box(80 + i * 280, 150, 240, 260, '#fff', LG, 5) + t(200 + i * 280, 240, d, 40, GR) + t(200 + i * 280, 340, n, 60, c) for i, (d, n, c) in enumerate([('1日目', '20回', G), ('2日目', '18回', R), ('3日目', '23回', LG)])) + t(460, 560, 'へっても、今の場所が分かる', 44, LG))),
 card(3, 'こうする', '4つを<br>' + HL('ぐるぐる回す'), 'やる → 見る → 考える → 次へ',
      'やってみる。見る。どうしたら良くなるか考える。次にためす。この4つを、ぐるぐる回します。', 'note',
      svg(loop())),
 card(4, 'むずかしい言葉', 'これが<br>' + HL('PDCA'), 'つまり継続的改善（よくすることを、ずっと続けること）',
      'これが、ピーディーシーエー、つまり、継続的改善。よくすることを、ずっと続けることです。', 'note',
      svg(word(80, 120, 'PDCA', 'つまり 継続的改善（けいぞくてきかいぜん）') + t(460, 480, 'よくすることを、ずっと続ける', 46, LG))),
 card(5, 'サロンなら', '今日の時間を見て<br>' + HL('直す所を1つ'), '（例）シャンプー25分 → 次はすすぎを見直す',
      'サロンなら、今日のシャンプーが何分だったか見る。次は、どこを短くできるか、1つだけ決めます。失敗した日も、今の場所が分かれば、前に進んでいます。', 'clock',
      svg(box(120, 100, 680, 300, '#fff', LG, 5) + t(460, 200, '今日のシャンプー', 44, G) + t(460, 320, '25分', 80, R) + t(460, 520, '次は、すすぎを見直す', 46, LG) + t(460, 640, '（例）', 34, GR))),
]
if __name__ == '__main__':
    W = sys.modules['make_w1130']; W.SRC = sys.argv[1] if len(sys.argv) > 1 else W.SRC
    base = json.load(open(os.path.join(HERE, '2026-12-09_fta_w1207.json')))
    sc = list(S); sc[0]['y'] = 600
    sc.append(giftcard(len(sc), DATE, '7日つづける ふりかえりフロー', 'つづける', 'note'))
    cfg = {k: v for k, v in base.items() if k not in ('scenes', 'meta', 'out')}
    cfg['size'] = [1080, 1920]; cfg['noAnim'] = True; cfg['tts'] = os.path.join(os.path.dirname(HERE), 'voicevox', 'tts_voices.py')
    cfg.update({'out': 'FTA_pdca.mp4', 'scenes': sc, 'meta': {'kw': 'つづける', 'word': 'PDCA', 'source': 'ideas/2026-12-24_pdca'}})
    json.dump(cfg, open(os.path.join(HERE, 'pdca_fta.json'), 'w'), ensure_ascii=False, indent=1); print('ok')
