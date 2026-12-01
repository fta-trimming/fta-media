# 12/7 の週の生産性リールのプレゼント（12/9〜12/12・A4 2ページ）。使い方: python3 gift_w1207.py [日付...]
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gift_w1123 import CSS, top, checks, table, foot, ROOT
from playwright.sync_api import sync_playwright
G = {}
G['2026-12-09'] = dict(file='blow_kit', name='縮れないブローの順番メモ', pages=[
 "<div class='tag'>🎁 縮れないブローの順番メモ</div><h1>ドライヤーの前に<br><span class='y'>ブロワーで水分を飛ばす</span></h1><p class='lead'>ドライヤーだけだと、熱で自然乾燥がおきたり、こぼれ風が当たったりして縮れやすくなります。伸ばし直しの時間が、むだになります。</p>"
 "<div class='steps'><div class='st'><b>①</b>タオルドライを<br>しっかり</div><div class='st'><b>②</b>ブロワーで<br>水分を飛ばす</div><div class='st'><b>③</b>スリッカーで<br>ゆっくり伸ばす</div></div>" +
 checks(['タオルドライを、しっかりしてからブローに入っている', 'ドライヤーの前に、ブロワーで水分を飛ばしている', 'ブロワーの強い風で、毛を伸ばしながら飛ばしている', 'スリッカーは、ゆっくりピンに毛をからませて伸ばしている', 'スタッフ全員が、同じ順番でブローしている']) +
 "<div class='hint'><b>カギは、ブロワーで水分をしっかり飛ばすこと。</b><br>ブロワーは熱が低いので、自然乾燥になる前に水分を飛ばせます。風が強いので、その風で毛も伸びます。</div>" + foot('2ページ目：ブローの時間の記録'),
 "<div class='tag'>ブローの時間の記録</div><h1>ブロワーを先にして<br><span class='y'>伸ばし直しがへったか</span></h1><p class='lead'>ブローにかかった時間と、伸ばし直しがあったかを書きます。</p>" +
 table(['日付', 'ワンコ（犬種）', 'ブロワーの時間', 'ブロー全体の時間', '伸ばし直し ○×'], ['（例）', 'トイプードル', '◯分', '◯分', '×'], 10, ['14%', '24%', '20%', '22%', '20%']) + foot('保存して見返してね')])
G['2026-12-10'] = dict(file='koutei_kit', name='1頭の時間を工程ごとに分ける表', pages=[
 "<div class='tag'>🎁 1頭の時間を工程ごとに分ける表</div><h1>1頭の時間を<br><span class='y'>工程ごとに分ける</span></h1><p class='lead'>1頭の時間をまとめてしか見ていないと、どこで時間がかかったか分かりません。工程ごとに分けると、むだが見えます。</p>"
 "<table><tr><th style='width:34%'>工程</th><th>（例）</th><th>あなたのお店</th></tr><tr class='ex'><td>シャンプー</td><td>30分</td><td></td></tr><tr class='ex'><td>ブロー</td><td>40分</td><td></td></tr><tr class='ex'><td>カット</td><td>40分</td><td></td></tr><tr class='ex'><td>仕上げ</td><td>10分</td><td></td></tr><tr><td><b>合計</b></td><td><b>120分</b></td><td></td></tr></table>" +
 checks(['1頭の時間を、工程ごとに書いている', 'いちばん時間がかかる工程を、1つ言える', '直すのは、その1つだけにしている']) +
 "<div class='hint'>※例の数字です（30＋40＋40＋10＝120分）。工程ごとの時間が分かると、1日に何頭入るかが読めます。</div>" + foot('2ページ目：工程ごとの記録'),
 "<div class='tag'>工程ごとの記録</div><h1>時間がかかった<br><span class='y'>工程を1つ見つける</span></h1><p class='lead'>目安より長くかかった工程に ○ をつけます。</p>" +
 table(['日付', 'ワンコ', 'シャンプー', 'ブロー', 'カット', '仕上げ', '合計'], ['（例）', 'トイプードル', '30分', '◯分', '40分', '10分', '◯分'], 10, ['12%', '18%', '14%', '14%', '14%', '14%', '14%']) + foot('保存して見返してね')])
G['2026-12-11'] = dict(file='makaseru_kit', name='新人さんに任せる順番表', pages=[
 "<div class='tag'>🎁 新人さんに任せる順番表</div><h1>新人さんには<br><span class='y'>タオルドライから任せる</span></h1><p class='lead'>全部を一度に教えようとすると、覚えきれず時間もかかります。仕上がりの土台になる工程から、1つずつ任せます。</p>"
 "<div class='steps'><div class='st'><b>①</b>タオルドライ</div><div class='st'><b>②</b>ブロワーで<br>水分を飛ばす</div><div class='st'><b>③</b>スリッカーで<br>伸ばす</div><div class='st'><b>④</b>次の工程へ</div></div>" +
 checks(['任せる工程を、1つずつ決めている', 'タオルドライから任せている', '「できた」の目安（水分の残り方など）を伝えている', '1つできたら、次の工程を任せている', '任せている間に、教える人が次のワンコに入れている']) +
 "<div class='hint'><b>タオルドライは、仕上がりの土台。</b><br>ここで水分が残ると、ブローの時間がのびます。</div>" + foot('2ページ目：任せた記録'),
 "<div class='tag'>任せた記録</div><h1>1つずつ任せて<br><span class='y'>できたら ○</span></h1><p class='lead'>新人さんごとに、任せた工程とできた日を書きます。</p>" +
 table(['新人さん', 'タオルドライ', 'ブロワー', 'スリッカー', '次の工程', 'メモ'], ['（例）◯◯さん', '○ ◯/◯', '練習中', '', '', '水分の残りに注意'], 8, ['18%', '16%', '16%', '16%', '14%', '20%']) + foot('保存して見返してね')])
G['2026-12-12'] = dict(file='zangyo_kit', name='最後の1頭 受付時刻の計算メモ', pages=[
 "<div class='tag'>🎁 最後の1頭 受付時刻の計算メモ</div><h1>残業は<br><span class='y'>最後の1頭で決まる</span></h1><p class='lead'>最後の予約をなんとなく入れていると、終わる時間を考えていないまま残業になります。コースごとに最後の受付時刻を決めます。</p>"
 "<table><tr><th style='width:30%'>コース</th><th>かかる時間（例）</th><th>最後の受付（例）</th><th>あなたのお店</th></tr><tr class='ex'><td>シャンプー</td><td>60分</td><td>18時</td><td></td></tr><tr class='ex'><td>カット</td><td>120分</td><td>17時</td><td></td></tr><tr><td></td><td></td><td></td><td></td></tr></table>" +
 "<div class='hint'>※例：閉店19時・カット120分なら、最後の受付は17時（19時−2時間）。17時半に受け付けると、30分の残業です。</div>" +
 checks(['閉店の時刻から、コースごとの最後の受付を決めている', 'スタッフ全員が、最後の受付時刻を知っている', '予約を入れるとき、終わる時刻を先に計算している']) + foot('2ページ目：終わった時刻の記録'),
 "<div class='tag'>終わった時刻の記録</div><h1>最後の1頭が<br><span class='y'>何時に終わったか</span></h1><p class='lead'>閉店より遅くなった日は、受付時刻とコースを見直します。</p>" +
 table(['日付', '最後のワンコ', 'コース', '受付時刻', '終わった時刻', '残業'], ['（例）', 'トイプードル', 'カット', '17:30', '19:30', '30分'], 10, ['12%', '22%', '14%', '16%', '18%', '18%']) + foot('保存して見返してね')])
def build(date):
    g = G[date]; d = os.path.join(ROOT, 'gift', date); os.makedirs(d, exist_ok=True); n = len(g['pages'])
    html = f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>" + "".join(f"<div class='page'>{top(g['name'], i+1, n)}{p}</div>" for i, p in enumerate(g['pages'])) + "</body></html>"
    hp = os.path.join(d, '_kit.html'); open(hp, 'w').write(html)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 794, 'height': 1123}, device_scale_factor=2160/794)
        pg.goto('file://' + hp); pg.wait_for_timeout(400)
        pg.pdf(path=os.path.join(d, g['file'] + '.pdf'), format='A4', print_background=True)
        for i, el in enumerate(pg.query_selector_all('.page')):
            png = os.path.join(d, f'kit_{i+1}.png'); el.screenshot(path=png)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', png, '-q:v', '1', os.path.join(d, f'kit_{i+1}.jpg')], check=True); os.remove(png)
        b.close()
    os.remove(hp); print(date, g['file'], 'ok')
if __name__ == '__main__':
    for k in (sys.argv[1:] or G): build(k)
