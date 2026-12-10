# 12/24（木）経営の回「値上げ」。12/10 11:31 藤原さん「生産性のネタで値上げ。いくら上がって何人離れれば赤字、何までなら黒字。小さい値上げか大きな値上げか。一番は頭数。上げる理由と付加価値も」
# 数字はすべて（例）：月70頭・1頭6,000円・毎月かかるお金36万円・月22日営業。neage_calc() で確かめる。
# 使い方: python3 make_neage1224.py <素材のフォルダ（IMG_3670.mp4）> → python3 build_fta.py 2026-12-24_fta_neage
import json, os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from make_w1130 import hook, card, gift_illus, svg, t, D, box, arrow, bubble, B, HL, RD, G, Y, R, LG, GR, person, row, clock
from make_w1123 import clipper
FIX, P, N, DAYS = 360000, 6000, 70, 22
def neage_calc():
    now = N * P - FIX
    out = {'now': now}
    for up in (300, 600, 1200):
        q = P + up
        out[up] = dict(same=N - math.ceil((now + FIX) / q), red=N - math.ceil(FIX / q) + 1, rows={l: (N - l) * q - FIX for l in (0, 6, 15, 16)}, noloss=N * up)
    out['plus1'] = DAYS * P
    return out
C = neage_calc()
assert C['now'] == 60000 and C[600]['same'] == 6 and C[600]['red'] == 16 and C[300]['same'] == 3 and C[300]['red'] == 13
assert C[1200]['same'] == 11 and C[1200]['red'] == 21 and C['plus1'] == 132000 and C[1200]['noloss'] == 84000
assert C[600]['rows'] == {0: 102000, 6: 62400, 15: 3000, 16: -3600}
DATE = '2026-12-24'
def giftcard(num, gname, kw, bg):
    return card(num, '🎁 プレゼント', gname.replace(' ', '<br>', 1), f"コメントに「{kw}」と書いてね",
                f"{gname}がほしい方は、コメントで、{kw}、と書いてね。", bg, gift_illus(DATE), 3.6, 0.8)
def col(x, head, up, same, red, hi):
    return (box(x, 40, 380, 560, '#fff7dc' if hi else '#eef5f0', LG if hi else 'none', 5 if hi else 0) + t(x + 190, 120, head, 46, G) + t(x + 190, 190, up, 40, GR)
            + t(x + 190, 290, '今と同じで いられる', 30, GR) + t(x + 190, 370, same, 70, '#111') + t(x + 190, 450, '赤字になる', 30, GR) + t(x + 190, 530, red, 70, R))
def bar(y, w, colr, lab, money):
    return t(60, y - 18, lab, 36, G, 'start') + box(60, y, w, 100, colr, r=16) + t(80 + w, y + 70, money, 52, colr if colr != Y else G, 'start')
RR = dict(kind='biz', cat='price', kw='値上げ', word='付加価値', head='値上げは「何頭まで離れても大丈夫か」を先に決める。その前に、まず頭数をふやす。',
 gift=('neage_kit', '値上げの前の 確かめシート'),
 footage=('IMG_3670.mp4', 1.0, 'お迎えのとき、受付でスタッフ（マスク）が飼い主さん（後ろ姿）に説明している場面（10/22 IMG_3670）'), scenes=[
 hook('「値上げしたら、離れるかも…」', '16頭で赤字', '600円上げたとき', '値上げで、お客様が離れるかも。600円上げて、16頭はなれると、赤字です。', 'IMG_3670.mp4', 1.0, 132,
      '月70頭・1頭6,000円・毎月かかるお金36万円（例）'),
 card(1, '600円上げると', '離れた頭数で<br>' + HL('赤字・黒字') + 'が決まる', '6頭までなら、今と同じ以上に残る',
      '600円上げても、6頭までなら、今と同じ。16頭はなれると、赤字です。', 'table',
      svg(t(460, 20, '離れた頭数 → 月に残るお金', 34, GR) + row(40, '0頭', '＋10.2万', '#111', '黒字') + row(190, '6頭', '＋6.2万', '#111', '今と同じ') + row(340, '15頭', '＋0.3万', '#c9c9c9', 'トントン', G) + row(490, '16頭', '−0.4万', R, '赤字')
          + t(460, 690, '今は月＋6万円（例）', 34, GR))),
 card(2, '小さく？大きく？', '大きく上げるほど<br>' + HL('離れてもいい頭数') + 'は多い', 'でも、離れる人も増えやすい',
      '大きく上げるほど、離れてもいい頭数は多い。でも、離れる人も増えやすい。先に、何頭までOKかを決めます。', 'note',
      svg(col(40, '小さく', '＋300円', '3頭まで', '13頭', False) + col(500, '大きく', '＋1,200円', '11頭まで', '21頭', True) + t(460, 680, '先に「何頭まで離れてOK」を決める', 38, LG)), 4.6),
 card(3, 'でも一番は', 'まず<br>' + HL('1日1頭ふやす'), '形はアタッチメントで作ると、時間が空く',
      'でも一番は、頭数。1日1頭ふやすと、月に13万円。値上げより、多く残ります。', 'clock',
      svg(clipper(760, 30, -20, 0.6) + bar(230, 640, LG, '1日1頭ふやす（22日）', '') + t(660, 300, '＋13.2万', 56, '#fff', 'end') + bar(460, 407, Y, '1,200円上げる（誰も離れなくても）', '＋8.4万')
          + t(460, 690, '空き枠がある・22日営業（例）', 32, GR)), 4.6),
 card(4, '上げるときは', '理由と<br>' + HL('付加価値') + 'をそろえる', '付加価値＝料金のほかに、うれしいこと',
      '上げるときは、理由と付加価値をそろえます。付加価値とは、料金のほかに、うれしいことです。', 'booking',
      svg("".join(box(60, 40 + i * 190, 800, 160, '#fff', LG, 5) + t(110, 140 + i * 190, s, 46, G, 'start') + t(840, 140 + i * 190, sm, 32, GR, 'end') for i, (s, sm) in enumerate([('① 上げる理由', '材料・時間・技術'), ('② 付加価値', 'お迎えで伝える3つ'), ('③ 早めにお知らせ', '1か月前から')]))
          + t(460, 680, '納得できると、離れにくい', 40, LG)), 4.6),
])
def write():
    base = json.load(open(os.path.join(HERE, '2026-12-09_fta_w1207.json')))
    sc = list(RR['scenes']); n = sum(1 for s in sc if s.get('num')) + 1
    sc.append(giftcard(n, RR['gift'][1], RR['kw'], 'note'))
    cfg = {k: v for k, v in base.items() if k not in ('scenes', 'meta', 'out')}
    cfg['size'] = [720, 1280]  # 素材は 720×1280（引きのばさない）
    cfg.update({'out': f'FTA_{DATE}_neage.mp4', 'scenes': sc, 'meta': {k: v for k, v in RR.items() if k != 'scenes'}})
    name = f'{DATE}_fta_neage'; json.dump(cfg, open(os.path.join(HERE, name + '.json'), 'w'), ensure_ascii=False, indent=1); return name
if __name__ == '__main__':
    print(write())
