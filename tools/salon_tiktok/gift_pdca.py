# 12/24 PDCA（継続的改善）のプレゼント（A4 2ページ）。中身は藤原さんの言葉だけ。数字は（例）。
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gift_w1214 as GW
from gift_w1123 import checks, table, foot
def tag(s): return f"<div class='tag'>{s}</div>"
def steps(xs): return "<div class='steps'>" + "".join(f"<div class='st'><b>{'①②③④'[i]}</b>{x}</div>" for i, x in enumerate(xs)) + "</div>"
GW.G = {}
GW.G['2027-01-pdca'] = dict(file='tsuzukeru_kit', name='今日の立ち位置 ふりかえりメモ', pages=[
 tag('🎁 今日の立ち位置 ふりかえりメモ') + "<h1>「できた」で終わると<br><span class='y'>そこで止まる</span></h1><p class='lead'>できた日も、できなかった日も、まず今の立ち位置を見ます。そこから、次に良くできる所を1つ決めて、また進みます。</p>"
 + steps(['やってみる', '今の立ち位置を<br>見る', '良くなる方法を<br>考える', '次に<br>ためす']) +
 checks(['今日やったことを、1つ書いた', '今の立ち位置（時間・回数・できた所）を書いた', '次に直す所を、1つだけ決めた', 'うまくいかなかった日も、書いた']) +
 "<div class='hint'><b>PDCA、つまり継続的改善（よくすることを、ずっと続けること）。</b><br>できた日も、失敗した日も、今の場所が分かれば前に進んでいます。</div>" + foot('2ページ目：1週間のふりかえり'),
 tag('1週間のふりかえり') + "<h1>毎日1行<br><span class='y'>今の立ち位置</span>を書く</h1><p class='lead'>同じことを1週間つづけて、少しずつ良くなっているかを見ます。</p>" +
 table(['日付', 'やったこと', '今の立ち位置', '次に直す所1つ'], ['（例）', 'シャンプー', '25分', 'すすぎの順番'], 9, ['12%', '26%', '26%', '36%']) + foot('保存して見返してね')])
if __name__ == '__main__':
    for d in GW.G: GW.build(d)
