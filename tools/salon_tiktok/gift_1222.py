# 12/22（火）集客リール「集客の流れ、2回目が抜けてる」のプレゼント（A4 2ページ）。12/12 藤原さんの集客の図の見直しから作成。
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gift_w1214 as GW
from gift_w1123 import checks, table, foot
GW.G['2026-12-22'] = dict(file='nagare_kit', name='集客の流れ 見直しシート', pages=[
 "<div class='tag'>🎁 集客の流れ 見直しシート</div><h1>入口をふやす前に<br><span class='y'>2回目までの流れ</span>をつなぐ</h1>"
 "<p class='lead'>看板やチラシを見た人も、スマホで口コミや写真を確かめてから予約します。新規で終わらせず、2回目につなぎ、通う人の紹介・口コミが次の入口になります。</p>"
 "<div class='steps'><div class='st'><b>①</b>見つける<br><small>マップ・SNS<br>看板・紹介</small></div><div class='st'><b>②</b>スマホで<br>確かめる</div><div class='st'><b>③</b>予約<br>はじめて</div><div class='st'><b>④</b>2回目に<br>つなぐ</div><div class='st'><b>⑤</b>通い続ける<br>→紹介・口コミ</div></div>"
 "<p class='lead' style='font-size:11pt'>⑤から生まれた紹介・口コミが、また①の入口にもどります。</p>" +
 checks(['①：Googleマップのお店の情報（写真・営業時間・料金）が今のものになっている', '②：スマホで見たとき、口コミ・仕上がりの写真・料金がすぐ分かる', '③：予約の方法（電話・LINE・ネット）が1か所に書いてある', '④：お迎えのときに、次に来る時期を伝えて次回予約をすすめている', '⑤：失客した方に、DM・LINEで声をかける時期を決めている']) +
 "<div class='hint'><b>まず見るところ</b><br>①の入口をふやす前に、④「2回目につなぐ」ができているかを確かめます。</div>" + foot('2ページ目：お店の流れを書きこむ'),
 "<div class='tag'>お店の流れを書きこむ</div><h1>どこで<br><span class='y'>止まっているか</span>を見つける</h1>"
 "<p class='lead'>①〜⑤のそれぞれで、今やっていることと、止まっている所を書きます。止まっている所から1つずつ直します。</p>" +
 table(['流れ', '今やっていること', '止まっている所', '次にやること'], ['（例）④ 2回目', 'お迎えで仕上がりを伝える', '次の時期を伝えていない', '次回予約をすすめる'], 8, ['18%', '28%', '27%', '27%']) + foot('保存して、見返してね')])
if __name__ == '__main__':
    GW.build('2026-12-22')
