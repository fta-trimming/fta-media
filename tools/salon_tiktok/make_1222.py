# 12/22（火）集客リール「集客の流れ、2回目が抜けてる」。12/12 7:37 藤原さんの集客の図を見直して作成（数字は使わない）。
# 使い方: python3 make_1222.py <素材のフォルダ> → python3 build_fta.py 2026-12-22_fta_1222
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from make_w1214 import giftcard, word, steps
from make_w1130 import hook, card, svg, t, box, arrow, B, HL, RD, G, Y, R, LG, GR
date = '2026-12-22'
def chip(x, y, w, s, fill='#eef5f0', col=G, size=34, st='none', sw=0): return box(x, y, w, 80, fill, st, sw, 20) + t(x + w / 2, y + 53, s, size, col)
# 入口をふやすだけの図（2回目が無い）
c1 = svg("".join(chip(40 + (i % 3) * 290, 40 + (i // 3) * 100, 260, s) for i, s in enumerate(['チラシ', '看板', 'SNS広告', 'ホームページ', 'インスタ', '紹介']))
         + arrow(460, 250, 460, 330) + chip(310, 340, 300, '新規のお客様', '#fff7dc', G, 38, LG, 5)
         + arrow(460, 430, 460, 500, R) + t(460, 570, '……2回目は？', 48, R) + t(460, 650, '入口ばかりふやしている', 38, GR))
# 今の流れ：見つける→スマホで確かめる→予約
c2 = steps([('見つける', 'マップ・看板'), ('確かめる', 'スマホで口コミ'), ('予約', 'その場で')], 1)
# 2回目につなぐ
c3 = steps([('はじめて', '新規'), ('2回目', '次回予約・トーク'), ('通い続ける', '単価・来店の間隔')], 1)
# 輪：通う→紹介・口コミ→新規
c4 = svg(chip(300, 30, 320, '新規', '#eef5f0', G, 40) + arrow(640, 70, 760, 200) + chip(600, 210, 300, '2回目', '#fff7dc', G, 40, LG, 5)
         + arrow(750, 300, 640, 430) + chip(300, 430, 320, '通い続ける', '#eef5f0', G, 40) + arrow(290, 470, 170, 300)
         + chip(20, 210, 300, '紹介・口コミ', '#eef5f0', G, 38) + arrow(170, 200, 290, 75)
         + t(460, 610, 'お店から、次の新規が生まれる', 40, LG) + t(460, 665, '失客した人は DM・LINEで呼び戻す', 32, GR))
r = dict(kind='biz', cat='new', kw='流れ', word='導線', head='集客は入口をふやすより、「2回目」までの流れを先につなぐ。', gift=('nagare_kit', '集客の流れ 見直しシート'),
 footage=('gaikan.mp4', 0.0, 'PAPAdeGIGI の外観（Googleビジネス用の写真 papa_gaikan1.jpg をゆっくり寄せて動画にしたもの）'), scenes=[
 hook('その集客の図、', '2回目', 'が抜けてない？', 'その集客の図、2回目に来てもらう所が、抜けていませんか。', 'gaikan.mp4', 0.0, 150),
 card(1, 'よくあること', '入口ばかり<br>' + RD('ふやしている'), 'チラシ・広告・SNS…新規で終わっている',
      'チラシ、広告、SNS。入口をふやしても、新規のお客様で矢印が終わっていると、売上は積み上がりません。', 'search', c1),
 card(2, 'むずかしい言葉', '今の' + HL('導線') + 'は<br>スマホを通る', '導線＝お客様が予約までたどる道すじ',
      '今の導線、つまり、お客様が予約までたどる道すじは、スマホを通ります。看板やチラシを見た人も、スマホで口コミや写真を確かめてから、予約します。', 'search', c2),
 card(3, 'いちばん大事', '新規の次は<br>' + HL('2回目につなぐ'), '次回予約・お迎えのトークで、ここを先に',
      'いちばん大事なのは、新規の次。お迎えのトークと次回予約で、2回目につなぎます。単価や来店の間隔は、その後です。', 'booking', c3),
 card(4, 'すると', 'お店から<br>' + HL('次の新規') + 'が生まれる', '通う人の紹介・口コミが、入口にもどる',
      '通い続けるお客様から、紹介や口コミが生まれて、また新規の入口にもどります。失客した方には、DMやLINEで声をかけます。', 'booking', c4),
])
if __name__ == '__main__':
    base = json.load(open(os.path.join(HERE, '2026-12-09_fta_w1207.json')))
    sc = list(r['scenes']); n = sum(1 for s in sc if s.get('num')) + 1
    sc.append(giftcard(n, date, r['gift'][1], r['kw'], sc[-1]['bg']['file'].split('/')[-1][:-4]))
    cfg = {k: v for k, v in base.items() if k not in ('scenes', 'meta', 'out')}
    cfg['size'] = [720, 1280]; cfg['tts'] = os.path.join(os.path.dirname(HERE), 'voicevox', 'tts_voices.py')
    cfg.update({'out': f'FTA_{date}_1222.mp4', 'scenes': sc, 'meta': {k: v for k, v in r.items() if k != 'scenes'}})
    json.dump(cfg, open(os.path.join(HERE, f'{date}_fta_1222.json'), 'w'), ensure_ascii=False, indent=1); print('ok')
