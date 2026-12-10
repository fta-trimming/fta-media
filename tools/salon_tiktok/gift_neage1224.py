# 12/24（木）経営の回「値上げ」のプレゼント（A4 2ページ）。数字はすべて（例）。make_neage1224.neage_calc で確かめた数字だけ。
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gift_w1214 as GW
from gift_w1123 import checks, table, foot
GW.G = {'2026-12-24': dict(file='neage_kit_v2', name='値上げの前の 確かめシート', pages=[
 "<div class='tag'>🎁 値上げの前の 確かめシート</div><h1>値上げは<br><span class='y'>「何頭まで離れて大丈夫か」</span>を先に決める</h1><p class='lead'>（例）月70頭・1頭6,000円・毎月かかるお金36万円のお店。今は月に6万円残ります。500円上げたとき、離れた頭数で残るお金が変わります。</p>"
 "<table><tr><th>離れた頭数</th><th>月に残るお金</th><th></th></tr><tr><td>0頭</td><td>＋9.5万円</td><td><b>黒字</b></td></tr><tr><td>5頭</td><td>＋6.3万円</td><td><b>今と同じ</b></td></tr><tr><td>14頭</td><td>＋0.4万円</td><td>トントン</td></tr><tr><td>15頭</td><td style='color:#e0412f'>−0.3万円</td><td style='color:#e0412f'><b>赤字</b></td></tr></table>"
 "<table><tr><th>上げる額（例）</th><th>今と同じでいられる</th><th>赤字になる</th></tr><tr><td>小さく ＋500円</td><td>5頭まで</td><td>15頭離れたら</td></tr><tr><td>＋1,000円</td><td>10頭まで</td><td>19頭離れたら</td></tr><tr><td>大きく ＋3,000円</td><td>23頭まで</td><td>31頭離れたら</td></tr></table>"
 "<div class='hint'><b>でも、一番は頭数。</b>1日1頭ふやすと（22日営業）月＋13.2万円。500円上げて誰も離れなくても＋3.5万円です。形はアタッチメントで作り、ハサミは仕上げだけにすると、1日1頭分の時間が空きます。</div>" + foot('2ページ目：上げる前にそろえること'),
 "<div class='tag'>上げる前にそろえること</div><h1>あなたのお店で<br><span class='y'>順番に</span>確かめる</h1>"
 "<div class='steps'><div class='st'><b>①</b>まず<br>頭数をふやす</div><div class='st'><b>②</b>何頭まで<br>離れてOKか</div><div class='st'><b>③</b>理由と<br>付加価値</div></div>"
 "<p class='lead'>②の数え方（例）：①毎月かかるお金36万円＋今残る6万円＝42万円　②42万円÷新しい料金6,500円＝約65頭　③70頭−65頭＝<b>5頭まで</b>なら今と同じ以上。</p>" +
 checks(['空き枠を、時短やリピートで埋められないか先に試した', '何頭まで離れても大丈夫か、数えてから上げる額を決めた', '上げる理由を、一言で言える（材料・時間・技術など）', '付加価値をそろえた（例：お迎えで今日のミリ数・気づいたこと・次の時期を伝える）', '1か月以上前から、店内とLINEでお知らせする']) +
 "<div class='hint'><b>付加価値（ふかかち）＝料金のほかに、うれしいこと。</b><br>理由と付加価値がそろうと、お客様は納得しやすく、離れにくくなります。</div>" + foot('保存して見返してね')])}
if __name__ == '__main__':
    GW.build('2026-12-24')
