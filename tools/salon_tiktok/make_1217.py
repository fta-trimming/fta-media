# 12/17（木）集客リール v3「初めての問い合わせは、安心の返事から」。12/12 17:37 藤原さん「いきなり料金・空き日で返信しない方がいい。初めての問い合わせに安心感のある返しを解説して」
# 使い方: python3 make_1217.py <素材のフォルダ> → python3 build_fta.py 2026-12-17_fta_1217
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from make_w1214 import giftcard, word, steps
from make_w1130 import hook, card, svg, t, box, B, HL, RD, G, Y, R, LG, GR
date = '2026-12-17'
def line(y, s, size=34, col=None): return t(460, y, s, size, col or G)
c1 = svg(box(100, 40, 720, 150, '#eef5f0') + line(105, '初めてなんですが、', 36) + line(155, 'うちの子、大丈夫ですか？', 36)
         + box(100, 240, 720, 150, '#fff', R, 4) + line(305, 'カット ◯◯円です。', 36, R) + line(355, '空きは ◯日と◯日です。', 36, R)
         + line(500, '…ちゃんと見てもらえるかな？', 40, GR) + line(600, '事務的だと、不安が残る', 40, R))
c2 = svg(word(80, 120, 'ヒアリング', 'まず相手の話を聞くこと') + line(520, '料金より先に、ワンコのことを聞く', 38, LG))
c3 = steps([('お礼と安心', '一言そえる'), ('ワンコを聞く', '犬種・年齢'), ('案内する', 'コース・日'), ], 1)
c4 = svg(box(60, 30, 800, 560, '#fff', LG, 4, 24)
         + line(100, 'お問い合わせ、ありがとうございます。', 32) + line(148, '初めてのサロンは、ドキドキしますよね。', 32)
         + line(240, 'ワンちゃんの犬種と年齢、', 32) + line(288, '気になっていること（皮ふ・毛玉・', 32) + line(336, 'こわがり など）を教えてください。', 32)
         + line(428, 'その子に合うコースと、', 32) + line(476, 'お時間をご案内します。', 32)
         + line(660, '聞いてから案内すると、安心して予約できる', 36, LG))
r = dict(kind='biz', cat='new', kw='返事', word='ヒアリング', head='初めての問い合わせには、いきなり料金・空き日ではなく、安心の一言とヒアリングから返す。', gift=('henji_kit_v3', '初めての問い合わせ 返事の見本'),
 footage=('v-mimi-front.mp4', 0.3, '仕上がったトイプードルが正面を向いている（OLLIE MAGIC のホームページ用の動画）'), scenes=[
 hook('初めての問い合わせ', 'いきなり料金', 'で返してない？', '初めての問い合わせに、いきなり料金と、空いている日だけを返していませんか。', 'v-mimi-front.mp4', 0.3, 132),
 card(1, 'よくあること', '初めての問い合わせに<br>' + RD('料金と空き日だけ'), '事務的で、飼い主さんの不安が残る',
      '初めての問い合わせに、料金と空いている日だけを返す。事務的で、飼い主さんの不安が残ります。', 'search', c1),
 card(2, 'むずかしい言葉', '最初の返事は<br>' + HL('ヒアリング'), 'ヒアリング＝まず相手の話を聞くこと',
      '最初の返事は、ヒアリング。つまり、まず相手の話を聞くことから始めます。', 'search', c2),
 card(3, 'こうする', '最初の返事は<br>' + HL('3つの順番'), 'お礼と安心 → ワンコを聞く → 案内する',
      'だから、最初の返事は、3つの順番で。お礼と、安心の一言。ワンコのことを聞く。そのうえで、合うコースと日にちを案内します。', 'booking', c3),
 card(4, '返事の見本', '聞いてから<br>' + HL('案内する'), '安心してから、予約の日を選べる',
      'たとえば、初めてのサロンはドキドキしますよね、と一言。犬種と年齢、気になっていることを聞いてから、その子に合うコースとお時間を案内します。', 'booking', c4),
])
if __name__ == '__main__':
    base = json.load(open(os.path.join(HERE, '2026-12-09_fta_w1207.json')))
    sc = list(r['scenes']); n = sum(1 for s in sc if s.get('num')) + 1
    sc.append(giftcard(n, date, r['gift'][1], r['kw'], sc[-1]['bg']['file'].split('/')[-1][:-4]))
    cfg = {k: v for k, v in base.items() if k not in ('scenes', 'meta', 'out')}
    cfg['size'] = [720, 1280]; cfg['tts'] = os.path.join(os.path.dirname(HERE), 'voicevox', 'tts_voices.py')
    cfg.update({'out': f'FTA_{date}_1217.mp4', 'scenes': sc, 'meta': {k: v for k, v in r.items() if k != 'scenes'}})
    json.dump(cfg, open(os.path.join(HERE, f'{date}_fta_1217.json'), 'w'), ensure_ascii=False, indent=1); print('ok')
