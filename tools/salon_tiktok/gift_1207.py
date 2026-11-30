# 12/7（月）育成：ゴールが見える表（A4 2ページ）。使い方: python3 gift_1207.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gift_w1130 import G, build
from gift_w1123 import checks, table, foot
G['2026-12-07'] = dict(file='goal_kit', name='ゴールが見える表', pages=[
 "<div class='tag'>🎁 ゴールが見える表</div><h1>新人さんの<br><span class='y'>ゴールを紙に書く</span></h1>"
 "<p class='lead'>どこまでできればいいか分からないと、目標が立てられません。ゴールを2段にして、教える人も新人さんも同じ紙を見ます。</p>"
 "<table><tr><th style='width:34%'></th><th>（例）</th><th>あなたのお店</th></tr>"
 "<tr class='ex'><td>🏁 大きなゴール</td><td>1頭を1人で仕上げる</td><td></td></tr>"
 "<tr><td>🚩 今月の小さなゴール</td><td>ドライを1人で</td><td></td></tr></table>"
 "<div class='steps'><div class='st'><b>①</b>シャンプー</div><div class='st'><b>②</b>ドライ</div><div class='st'><b>③</b>足回り</div><div class='st'><b>④</b>顔</div></div>"
 "<div class='hint'>※順番は例です。お店でやっている順に書きかえてください。</div>" +
 checks(['大きなゴールを、1つの文で書いている', '今月の小さなゴールを、1つだけ決めている', '教える人と新人さんが、同じ紙を見ている', 'できたら、日付を書いて ✓ を付けている']) + foot('2ページ目：できた記録'),
 "<div class='tag'>できた記録</div><h1>「次はここ」が<br><span class='y'>ひと目で分かる</span></h1><p class='lead'>1人でできたら、日付を書きます。次の空いている段が、来月の小さなゴールです。</p>" +
 table(['順番', 'できるようになること', '教えた日', '1人でできた日', '✓'], ['①', '（例）シャンプー', '◯月◯日', '◯月◯日', '✓'], 9, ['10%', '38%', '18%', '22%', '12%']) +
 "<div class='hint'><b>🏁 大きなゴール：</b>＿＿＿＿＿＿＿＿＿＿＿＿＿＿＿＿＿＿</div>" + foot('保存して見返してね')])
if __name__ == '__main__': build('2026-12-07')
