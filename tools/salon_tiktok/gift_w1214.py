# 12/14 の週の生産性リールのプレゼント（12/14〜12/19・A4 2ページ）。使い方: python3 gift_w1214.py [日付...]
# 12/9 の「来週の分を先に作る」係が作成。中身は藤原さんの話・note・司令室の決まりにある事実だけ。数字の例は（例）。
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gift_w1123 import CSS, top, checks, table, foot, ROOT
from playwright.sync_api import sync_playwright
G = {}
G['2026-12-14'] = dict(file='sakiyomi_kit', name='2〜3手先を伝える 教え方メモ', pages=[
 "<div class='tag'>🎁 2〜3手先を伝える 教え方メモ</div><h1>切り方といっしょに<br><span class='y'>「次はどこにつながるか」</span>を伝える</h1><p class='lead'>新人さんは「ここをどう切ろう」と、目の前の1か所に集中しやすい。ベテランは、そこを切ると次にどこへつながるか、左右のバランス、奥行きまで見ています。</p>"
 "<div class='steps'><div class='st'><b>①</b>ここを<br>どう切るか</div><div class='st'><b>②</b>次に<br>どこへつながるか</div><div class='st'><b>③</b>左右の<br>バランス</div><div class='st'><b>④</b>奥行き</div></div>" +
 checks(['教えるとき、切り方だけで終わらせていない', '「ここを切ると、次はどこにつながるか」も言葉にしている', '左右のバランスを、いっしょに確かめている', '奥行き（横から見た形）も、いっしょに見ている', 'がむしゃらに練習させる前に、考え方をセットで伝えている']) +
 "<div class='hint'><b>段取り（だんどり）＝先を読んで、次の手を決めておくこと。</b><br>ベテランは、これがスキルとして身についているので、意識しなくても手が動きます。</div>" + foot('2ページ目：伝えた記録'),
 "<div class='tag'>伝えた記録</div><h1>切り方と<br><span class='y'>「次」をセットで伝えたか</span></h1><p class='lead'>新人さんに教えた日に、何を伝えたかを書きます。</p>" +
 table(['日付', '新人さん', '教えた所', '次につながる所', 'メモ'], ['（例）', '◯◯さん', '後肢の後ろ側', '前側・左右', '左右を見てから'], 9, ['12%', '18%', '22%', '24%', '24%']) + foot('保存して見返してね')])
G['2026-12-15'] = dict(file='manual_kit', name='誰でもできるやり方 書き直しシート', pages=[
 "<div class='tag'>🎁 誰でもできるやり方 書き直しシート</div><h1>マニュアルは<br><span class='y'>「誰でもできるやり方」</span>に決め直す</h1><p class='lead'>できる人のやり方をそのまま書いても、新人さんはまねできません。このままだと、属人化（その人しかできない状態）のままです。</p>"
 "<table><tr><th style='width:46%'>前（できる人の言葉）</th><th>後（誰でもできる言葉）</th></tr><tr class='ex'><td>「このくらい」</td><td>「19mm」（例）</td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr><tr><td></td><td></td></tr></table>" +
 checks(['「このくらい」「いい感じに」を、数字か言葉に書きかえた', 'ミリ数と、切る順番を書いた', '新人さんが読んで、そのとおりにできるか試した']) +
 "<div class='hint'>チェーンストアでは、本部がやり方を決めてマニュアルにし、どの店でも同じ品質にします（渥美俊一『チェーンストア組織の基本』ダイヤモンド社）。トリミングサロンでも、やり方を先に決めておくと、だれが切ってもそろいます。</div>" + foot('2ページ目：書き直しの記録'),
 "<div class='tag'>書き直しの記録</div><h1>新人さんが<br><span class='y'>そのとおりにできたか</span></h1><p class='lead'>書き直したマニュアルで新人さんがやってみて、できたら ○。</p>" +
 table(['日付', '書き直した所', '前の言葉', '後の言葉', 'できた ○×'], ['（例）', '後肢', 'このくらい', '19mm', '○'], 9, ['12%', '22%', '22%', '24%', '20%']) + foot('保存して見返してね')])
G['2026-12-16'] = dict(file='mieru_kit', name='見えない所を見える形にする手順書の見本', pages=[
 "<div class='tag'>🎁 見えない所を見える形にする手順書の見本</div><h1>新人さんは<br><span class='y'>目に見えるものだけで動く</span></h1><p class='lead'>新人さんが見ているのは、鏡に映る正面と自分の手元。なぜこの順番か、後ろ側、次の工程――見えない裏側は、口で言っても残りにくいです。</p>"
 "<div class='steps'><div class='st'><b>①</b>写真を<br>つける</div><div class='st'><b>②</b>ミリ数と<br>順番を書く</div><div class='st'><b>③</b>できたかを<br>目で確かめる</div></div>" +
 checks(['手順書に、その工程の写真がついている', 'ミリ数と、切る順番が書いてある', '後ろ側・内側など、鏡に映らない所の写真がある', '刈り終わりに、裏側を目で確かめる1枚がある']) +
 "<div class='hint'><b>可視化（かしか）＝目で見える形にすること。</b><br>裏側を見える形にしておくと、新人さんは自分で確かめながら進められます。</div>" + foot('2ページ目：手順書の書き方'),
 "<div class='tag'>手順書の書き方</div><h1>1工程を<br><span class='y'>1行で書く</span></h1><p class='lead'>写真の番号と、ミリ数・順番・確かめる所を書きます。</p>" +
 table(['順番', '工程', 'ミリ数', '写真の番号', '確かめる所'], ['（例）①', '後肢の後ろ側', '13mm', '写真1', '内側も同じ長さか'], 9, ['12%', '24%', '16%', '18%', '30%']) + foot('保存して見返してね')])
G['2026-12-17'] = dict(file='henji_kit', name='問い合わせの最初の返事 見本', pages=[
 "<div class='tag'>🎁 問い合わせの最初の返事 見本</div><h1>最初の返事に<br><span class='y'>料金・時間・空いている日</span></h1><p class='lead'>「ありがとうございます」だけの返事だと、聞きたいことがまだ分からず、やりとりの途中で止まりやすくなります。予約までの流れで、最初の返事がボトルネック（流れがつまる所）になりやすいです。</p>"
 "<table><tr><th style='width:30%'>書くこと</th><th>見本（例）</th><th>あなたのお店</th></tr><tr class='ex'><td>料金</td><td>トイプードル カット ◯◯円〜</td><td></td></tr><tr class='ex'><td>かかる時間</td><td>約2時間</td><td></td></tr><tr class='ex'><td>空いている日</td><td>◯/◯（◯）10時・◯/◯（◯）13時</td><td></td></tr></table>" +
 checks(['最初の返事に、料金を書いている', 'かかる時間を書いている', '空いている日を2〜3個書いている', 'そのまま日にちを選んでもらえる書き方にしている']) +
 "<div class='hint'>※見本の料金・時間・日にちは例です。お店のメニューに合わせて書きかえてください。</div>" + foot('2ページ目：返事の記録'),
 "<div class='tag'>返事の記録</div><h1>3つを書いた返事で<br><span class='y'>予約になったか</span></h1><p class='lead'>問い合わせごとに、3つを書いたかと、予約になったかを書きます。</p>" +
 table(['日付', 'ワンコ（犬種）', '料金', '時間', '空き日', '予約 ○×'], ['（例）', 'トイプードル', '○', '○', '○', '○'], 10, ['14%', '26%', '14%', '14%', '14%', '18%']) + foot('保存して見返してね')])
G['2026-12-18'] = dict(file='goukaku_kit', name='工程ごとの合格の目安表', pages=[
 "<div class='tag'>🎁 工程ごとの合格の目安表</div><h1>新人さんのデビューは<br><span class='y'>年数より合格で決める</span></h1><p class='lead'>「1年たったから」で任せると、できているかは人によってちがいます。工程ごとに合格の目安を決めて、合格したら次へ進みます。</p>"
 "<div class='steps'><div class='st'><b>①</b>シャンプー</div><div class='st'><b>②</b>ブロー</div><div class='st'><b>③</b>部分カット</div><div class='st'><b>④</b>全身カット</div></div>" +
 checks(['工程ごとに、合格の目安を言葉で決めている', '合格は、1回できたかではなく、何度やっても同じにできるかで見ている', '合格したら、次の工程に進んでいる', '新人さんも、自分の合格の目安を知っている']) +
 "<div class='hint'><b>再現性（さいげんせい）＝何度やっても同じにできること。</b><br>床屋さんのチェーンでも、カットを型に分けて、合格したら次へ進むやり方があります（QBハウス・WWDJAPANの記事）。</div>" + foot('2ページ目：合格の記録'),
 "<div class='tag'>合格の記録</div><h1>工程ごとに<br><span class='y'>合格した日</span>を書く</h1><p class='lead'>合格したら日付を書いて、次の工程へ。</p>" +
 table(['新人さん', 'シャンプー', 'ブロー', '部分カット', '全身カット', 'メモ'], ['（例）◯◯さん', '○ ◯/◯', '練習中', '', '', '乾かし残しに注意'], 8, ['18%', '15%', '15%', '15%', '15%', '22%']) + foot('保存して見返してね')])
G['2026-12-19'] = dict(file='soroeru_kit', name='担当が変わってもそろえる お伝えメモ', pages=[
 "<div class='tag'>🎁 担当が変わってもそろえる お伝えメモ</div><h1>お迎えで伝えることを<br><span class='y'>3つに決める</span></h1><p class='lead'>担当ごとにお迎えで話すことがちがうと、お客様は「前と同じかな」と気になります。伝えることをそろえておくと、担当が変わっても続けて来てもらえます。</p>"
 "<div class='steps'><div class='st'><b>①</b>今日の<br>ミリ数</div><div class='st'><b>②</b>気づいた<br>皮ふや毛のこと</div><div class='st'><b>③</b>次に来る<br>時期</div></div>" +
 checks(['お迎えで伝える3つを、スタッフ全員が知っている', '今日のミリ数を、カルテに書いてから伝えている', '施術中に気づいた皮ふや毛のことを伝えている', '次に来る時期を、お店から提案している']) +
 "<div class='hint'><b>標準化（ひょうじゅんか）＝みんなで同じやり方にそろえること。</b><br>話し方まで同じにする必要はありません。伝える中身を3つにそろえるだけです。</div>" + foot('2ページ目：お伝えの記録'),
 "<div class='tag'>お伝えの記録</div><h1>3つを<br><span class='y'>伝えたか</span></h1><p class='lead'>お迎えのあとに ○ をつけます。</p>" +
 table(['日付', 'ワンコ', '担当', 'ミリ数', '気づいたこと', '次の時期'], ['（例）', 'トイプードル', '◯◯', '○', '○', '○ 1か月後'], 10, ['12%', '20%', '14%', '14%', '20%', '20%']) + foot('保存して見返してね')])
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
