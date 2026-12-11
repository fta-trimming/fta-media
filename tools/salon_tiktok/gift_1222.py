# 12/22（火）集客リール「集客の流れ、2回目が抜けてる」のプレゼント（A4 2ページ）。12/12 藤原さんの集客の図の見直しから作成。
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gift_w1214 as GW
from gift_w1123 import checks, table, foot
from flow1222 import flow
GW.G['2026-12-22'] = dict(file='nagare_kit', name='集客の流れ 見直しシート', pages=[
 "<div class='tag'>🎁 集客の流れ 見直しシート</div><h1>入口をふやす前に<br><span class='y'>2回目までの流れ</span>をつなぐ</h1>"
 "<div style='margin:3mm auto 0;width:590px'>" + flow() + "</div>" + foot('2ページ目：チェックと書きこみ'),
 "<div class='tag'>チェックと書きこみ</div><h1>どこで<br><span class='y'>止まっているか</span>を見つける</h1>" +
 checks(['①：Googleマップのお店の情報（写真・営業時間・料金）が今のものになっている', '②：スマホで見たとき、口コミ・仕上がりの写真・料金がすぐ分かる', '③：予約の方法（電話・LINE・ネット）が1か所に書いてある', '④：お迎えのときに、次に来る時期を伝えて次回予約をすすめている', '⑤：通う人に紹介・口コミをお願いしている','失客：失客した方に、DM・LINEで声をかける時期を決めている']) +

 table(['流れ', '今やっていること', '止まっている所', '次にやること'], ['（例）④ 2回目', 'お迎えで仕上がりを伝える', '次の時期を伝えていない', '次回予約をすすめる'], 4, ['18%', '28%', '27%', '27%']) + foot('保存して、見返してね')])
if __name__ == '__main__':
    GW.build('2026-12-22')
