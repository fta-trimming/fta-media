# 12/21（月）育成リール「様子を見ながら、何度でも伝える」。12/11 9:33 藤原さんの文から作成（数字・事実は文のまま）。
# 使い方: python3 make_1221.py <素材のフォルダ> → python3 build_fta.py 2026-12-21_fta_1221
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from make_w1214 import giftcard, word, steps
from make_w1130 import hook, card, svg, t, box, bubble, person, B, HL, RD, G, Y, R, LG, GR, arrow
date = '2026-12-21'
r = dict(kind='reel', cat='staff', kw='何度でも', word='定着', head='新人さんは、様子を見ながら、何度でも伝える。', gift=('nandodemo_kit', '何度でも伝える 声かけメモ'),
 footage=('cut1211_v2.mp4', 81.0, '仕上げのバランスを見ている手元（12/11 カット中心の素材・720）'), scenes=[
 hook('「昨日はできたのに…」', '何度でも', '伝えていい', '昨日できていたことが、今日はうまくできない。新人のうちは、そういう日があります。', 'cut1211_v2.mp4', 81.0, 132),
 card(1, 'よくあること', '「やる気が足りない」と<br>' + RD('決めつけない'), '萎縮して、分からないことを聞けなくなる',
      'そんな日に、やる気が足りない、と決めつけると、新人さんは萎縮して、分からないことを聞きづらくなります。', 'table',
      svg(person(230, 190, LG, 1.1) + bubble(40, 40, 380, 110, 'やる気が足りない！', 38, R, '#fff', R) + person(660, 220, Y, .95) + bubble(520, 60, 340, 110, '……聞けない', 38, GR, '#fff', GR) + t(460, 640, '責めると、質問が止まる', 42, R))),
 card(2, 'むずかしい言葉', '身につく＝<br>' + HL('定着') + 'まで時間がいる', '定着＝声をかけなくても、できるようになること',
      '一度伝えたことも、すぐに身につくわけではありません。分かる、できる、そして声をかけなくてもできる、つまり、定着するまでには、何度も練習する時間が必要です。', 'note',
      steps([('分かる', '説明を聞いて'), ('できる', '自分でやって'), ('定着', '声なしでできる')], 2)),
 card(3, 'こうする', 'まず<br>' + HL('どこで迷ってるか聞く'), '例）「今、どこから乾かすか迷ってる？」',
      '何回も言っているのに、と思う場面こそ、聞いてみます。たとえば、今、どこから乾かすか迷ってる？', 'table',
      svg(person(200, 200, LG, 1.1) + bubble(320, 90, 560, 130, 'どこから乾かすか迷ってる？', 38, G, '#fff', LG) + person(700, 420, Y, .85) + t(460, 650, '今どこまで分かっているかを聞く', 40, LG))),
 card(4, 'こうする', '伝えるのは<br>' + HL('1つにしぼる'), '例）「まずはここから乾かそう」',
      'そのうえで、次に意識してほしいことを、1つにしぼって伝えます。まずは、ここから乾かそう。次の日にまた迷っていたら、同じことでも、その場でもう一度伝えます。', 'table',
      svg(box(80, 90, 760, 170, '#fff7dc', LG, 5) + t(460, 195, '「まずはここから乾かそう」', 52, G) + arrow(460, 280, 460, 360) + box(80, 380, 760, 170, '#eef5f0') + t(460, 450, '次の日も迷ったら', 40, GR) + t(460, 515, '同じことを、その場でもう一度', 44, LG))),
 card(5, '見るところ', 'その日の出来より<br>' + HL('迷う時間'), '数日・数週間で、自分でできる場面がふえたか',
      'その日の出来だけで判断せず、前より迷う時間が短くなったか、自分でできる場面が増えたかを、数日、数週間かけて見ていきましょう。', 'clock',
      svg(box(80, 120, 340, 330, '#f1f1f1') + t(250, 210, '1週目', 44, GR) + t(250, 320, '迷う 長い', 46, R) + arrow(440, 285, 490, 285) + box(500, 120, 340, 330, '#eef5f0', LG, 5) + t(670, 210, '数週間後', 44, LG) + t(670, 320, '迷う 短い', 46, LG) + t(460, 590, '自分でできる場面がふえた', 44, LG))),
])
if __name__ == '__main__':
    base = json.load(open(os.path.join(HERE, '2026-12-09_fta_w1207.json')))
    sc = list(r['scenes']); n = sum(1 for s in sc if s.get('num')) + 1
    sc.append(giftcard(n, date, r['gift'][1], r['kw'], sc[-1]['bg']['file'].split('/')[-1][:-4]))
    cfg = {k: v for k, v in base.items() if k not in ('scenes', 'meta', 'out')}
    cfg['size'] = [720, 1280]; cfg['tts'] = os.path.join(os.path.dirname(HERE), 'voicevox', 'tts_voices.py')
    cfg.update({'out': f'FTA_{date}_1221.mp4', 'scenes': sc, 'meta': {k: v for k, v in r.items() if k != 'scenes'}})
    json.dump(cfg, open(os.path.join(HERE, f'{date}_fta_1221.json'), 'w'), ensure_ascii=False, indent=1); print('ok')
