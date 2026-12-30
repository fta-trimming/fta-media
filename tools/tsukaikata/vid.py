import sys,json,os,re,math,wave,subprocess
import kits
# scene: page, cam(selector or None), cap(2行・**で黄色), ops[(種類,selector,文字,開始の割合)], voice
def cell(r,c,t=0): return f"table:nth-of-type({t+1}) tr:nth-child({r+1}) >*:nth-child({c+1})"
def tr(r): return f"table tr:nth-child({r+1})"
def chk(n): return f".row:nth-child({n}) .bx"
def row(r,vals,s=.12,e=.85): return [('w',cell(r,i),v,s+(e-s)*i/len(vals)) for i,v in enumerate(vals)]
S={}
S['tenaoshi']=[
 (0,None,['手直しを減らす','**最終チェック表**'],[],'手直しを減らす、最終チェック表の、使い方です。'),
 (0,'.steps',['手直しが出るのは','**毛が落ちる 下の部分**'],[('h','.steps','',.45)],'手直しが出やすいのは、毛が落ちる、下の部分です。仕上げの前に、この4つを、順番に見ます。'),
 (0,'.row:nth-child(2)',['コームで引き出せたら','**印をつける**'],[('c',chk(1),'',.3),('c',chk(2),'',.6)],'落ちる所を、意識して切る。コームで、しっかり引き出す。できたら、しるしをつけます。'),
 (0,'.row:nth-child(4)',['落ち着かせてから','**最後に見る**'],[('c',chk(3),'',.25),('c',chk(4),'',.6)],'上げた毛を、落ち着かせてから、最終チェックをします。'),
 (1,tr(3),['手直しが出た日は','**1行だけ書く**'],row(2,['12/30','トイプードル','前肢の下','×','コームで下まで']),'手直しが出た日は、2ページ目に、1行書きます。例えば、前肢の下。引き出せていたかは、バツ。次に見る所は、コームで下まで。'),
 (1,tr(4),['同じ所が続いたら','**次はそこから見る**'],[('w',cell(3,2),'前肢の下',.1),('w',cell(4,2),'前肢の下',.25),('h',cell(3,2),'',.45)],'同じ所が、続いていたら、次の仕上げは、そこを先に見ます。'),
 (0,None,['まずは 1頭から','**書いてみる**'],[],'まずは、1頭から、書いてみてください。')]
S['hitobun']=[
 (0,None,['強みを1文にする','**1文シート**'],[],'強みを、飼い主さんの言葉にする、いちぶんシートの、使い方です。'),
 (0,'table',['まず 悩みを','**ひとつだけ選ぶ**'],[('h',cell(1,0),'',.35)],'最初に、いちばん喜ばれている悩みを、ひとつだけ選びます。例えば、フケや、かゆみ。'),
 (0,'table',['次に ウリと','**飼い主さんに良いこと**'],[('h',cell(1,1),'',.08),('h2',cell(1,2),'',.5)],'次に、お店のウリ。シャンプーの仕上がり。そして、飼い主さんにとって、良いこと。さっぱり、気持ちよく。'),
 (0,'table',['つなげると','**1文になる**'],[('w',cell(2,0),'フケ・かゆみの子に',.05),('w',cell(2,1),'シャンプーの仕上がりで',.3),('w',cell(2,2),'さっぱり、気持ちよく',.6)],'つなげて書きます。フケ、かゆみの子に、シャンプーの仕上がりで、さっぱり、気持ちよく。これで、いちぶんです。'),
 (0,'.row:nth-child(3)',['写真は 同じ角度で','**3例そろえる**'],[('c',chk(1),'',.05),('c',chk(2),'',.15),('c',chk(3),'',.6)],'その悩みの子の、仕上がり写真を、同じ角度、同じ光で、3つそろえます。'),
 (1,tr(3),['見せた日を','**記録する**'],row(2,['12/29','Googleマップ','フケ・かゆみの子に…','正面・窓の光','○']),'2ページ目には、出した日と、場所、使ったいちぶん、写真を書きます。予約が入ったら、マルをつけます。'),
 (0,None,['まずは 悩みを1つ','**書いてみる**'],[],'まずは、悩みをひとつ、書いてみてください。')]
S['karte']=[
 (0,None,['次の人が迷わない','**カルテの書き方**'],[],'次の人が迷わない、カルテの書き方メモの、使い方です。'),
 (0,'table',['① 基準を決める','**あごのライン**'],[('h',tr(1),'',.35)],'最初に、基準を書きます。例えば、あごのラインを基準に。'),
 (0,'table',['② 何cmか書く','**あごより 1cm上**'],[('h',tr(2),'',.2)],'次に、そこから何センチか。あごより、1センチ上。これで、次の人も、切る所が分かります。'),
 (0,'table',['③ 理由も書く','**なぜ短くするのか**'],[('h',tr(3),'',.2)],'そして、なぜ、も書きます。お手入れが、難しくなってきたので、短く。飼い主さんの気持ちが、分かります。'),
 (1,tr(3),['カルテと同じことを','**1行で書く**'],row(2,['12/28','トイプードル','あごのライン','1cm上','お手入れが大変']),'2ページ目は、記録です。ワンコ、基準、何センチ、なぜ。この順番で、1行書きます。'),
 (1,tr(3),['次の人が切ったら','**同じ形か 見る**'],[('w',cell(2,5),'○',.6),('h',cell(2,5),'',.65)],'次の人が切って、同じ形にできたら、マル。バツなら、書き方を、もう少し細かくします。'),
 (0,None,['まずは 1頭から','**書いてみる**'],[],'まずは、次の1頭から、書いてみてください。')]
S['isshukan']=[
 (0,None,['1頭ごとに書く','**1週間 施術時間メモ**'],[],'1週間、施術時間メモの、使い方です。'),
 (1,tr(3),['工程ごとに','**何分か書く**'],row(2,['1日目','トイプードル','30分','40分','30分','100分']),'使うのは、2ページ目です。1頭終わったら、シャンプー、ドライ、カット、それぞれ何分だったかを書いて、合計を出します。'),
 (1,tr(3),['いちばん長い所に','**★をつける**'],[('w',cell(2,3),'　　　★',.45),('h',cell(2,3),'',.5)],'その中で、いちばん長い工程に、星をつけます。この子は、ドライです。'),
 (1,tr(4),['1週間','**つづけて書く**'],row(3,['2日目','シーズー','25分','35分★','30分','90分'],.03,.45)+row(4,['3日目','シュナウザー','25分','45分★','35分','105分'],.45,.92),'これを、1週間つづけます。1日1頭からでも、大丈夫です。'),
 (1,tr(3),['★が多い所が','**詰まり所**'],[('h',cell(3,3),'',.2)],'星が多い所が、ボトルネック。つまり、全体の流れを止めている、詰まり所です。'),
 (0,'.row:nth-child(4)',['次の週は','**そこだけ見直す**'],[('c',chk(1),'',.05),('c',chk(2),'',.15),('c',chk(3),'',.25),('c',chk(4),'',.6)],'次の週は、その工程だけを、見直します。全部を、いっぺんに変えなくて、大丈夫です。'),
 (0,None,['まずは 今日の1頭','**書いてみる**'],[],'まずは、今日の1頭から、書いてみてください。')]
S['auhito']=[
 (0,None,['採用の前に使う','**合う人シート**'],[],'合う人を、言葉にするシートの、使い方です。'),
 (0,'#f1',['まず お店のことを','**3行で書く**'],[('w','#f1 .ln:nth-of-type(1) i','（例）ワンコの負担を減らす',.3),('w','#f1 .ln:nth-of-type(2) i','（例）分からない時に聞ける人',.5),('w','#f1 .ln:nth-of-type(3) i','（例）早さだけを大事にする人',.72)],'最初に、3行で書きます。大事にしていること。合う人。合わない人。短い言葉で、大丈夫です。'),
 (0,'#f3',['求人にも','**同じ言葉を使う**'],[('h','#f2','',.1),('h2','#f3','',.6)],'求人には、合う人も、合わない人も、書きます。そのあと、見学や、体験の日を、つくります。'),
 (1,'#q2',['面接の質問は','**全員 同じにする**'],[('w','#q1 i','（例）ワンコと接する時、大事にしていることは？',.15)],'面接では、全員に、同じ質問をします。同じ質問だと、答えを、くらべやすくなります。'),
 (0,'#f5',['最後に 3行と','**くらべる**'],[('h','#f5','',.1),('h2','#f7','',.6)],'最後に、最初の3行と、合っているかを見ます。合わないときは、とりあえず採用、にしません。'),
 (1,'#b2',['2ページ目は','**見える所に貼る**'],[('w','#b1 i','（例）ワンコの負担を減らす',.1),('w','#b2 i','（例）分からない時に聞ける人',.4)],'2ページ目は、ポスターです。大きく書いて、面接のときに、見える所に貼ります。'),
 (0,None,['まずは 3行だけ','**書いてみる**'],[],'まずは、3行だけ、書いてみてください。')]
S['yoyaku']=[
 (0,None,['次はこの週','**予約カレンダー**'],[],'次はこの週、予約カレンダーの、使い方です。'),
 (0,'#p1',['お帰りのときに','**次の週を伝える**'],[('h','#p1','',.2)],'お帰りのときに、次は、この週ですね、と伝えます。おすすめは、1か月に、1回です。'),
 (1,'.wk:nth-child(2)',['左に 週の日付を','**先に書いておく**'],[('w',f'.wk:nth-child({i+1}) .d i',t,.15+.17*i) for i,t in enumerate(['1/25','2/1','2/8','2/15'])],'2ページ目の、左に、週の日付を、先に書いておきます。'),
 (1,'.wk:nth-child(2)',['きまったら','**肉球を1つぬる**'],[('p','.wk:nth-child(2) .paw:nth-of-type(1)','',.5),('h','.wk:nth-child(2)','',.1)],'2月1日の週に、1頭きまりました。その週の、肉球を、1つぬります。'),
 (1,'.wk:nth-child(3)',['ぬっていくと','**先の週が見える**'],[('p',f'.wk:nth-child({r}) .paw:nth-of-type({c})','',.05+.8*k/14) for k,(r,c) in enumerate([(1,1),(1,2),(2,2),(1,3),(2,3),(1,4),(4,1),(2,4),(1,5),(4,2),(2,5),(1,6),(4,3),(3,1)])],'つづけていくと、先の週が、目で見えます。多い週と、まだ空いている週が、すぐ分かります。'),
 (1,'.wk:nth-child(3)',['空いている週が','**早めに分かる**'],[('h','.wk:nth-child(3)','',.1)],'先が見えると、休みや、シフトも、決めやすくなります。'),
 (0,None,['まずは 次の1頭','**伝えてみる**'],[],'まずは、次の1頭から、伝えてみてください。')]

# 1/4 の週（12/30 の係）
S['junban']=[
 (0,None,['迷わない','**アタッチメントの順番メモ**'],[],'迷わない、アタッチメントの順番メモの、使い方です。'),
 (0,'table',['順番を','**1つに決めて書く**'],[('h',tr(1),'',.2),('h2',tr(7),'',.6)],'1ページ目は、テディベアの顔の例です。頭から始めて、最後は、鼻のまわり。この7か所の順番で、かけます。'),
 (0,'.row:nth-child(1)',['決めたら','**印をつける**'],[('c',chk(1),'',.3),('c',chk(2),'',.65)],'お店の順番を、1つに決めて書けたら、印をつけます。新人さんにも、紙を見ながら、同じ順番でやってもらいます。'),
 (1,tr(2),['犬種・スタイルごとに','**1行で書く**'],row(2,['トイプードル カット','頭','サイド','あご下','マズル上','目・鼻']),'2ページ目には、よく来る犬種やスタイルごとに、順番を1行で書きます。'),
 (1,tr(2),['書いた順番で','**みんな同じに**'],[('h',tr(2),'',.2)],'書いた順番で、みんな同じようにかけます。次はどこ？で、手が止まりません。'),
 (0,None,['まずは よく来る犬種を','**1つ書いてみる**'],[],'まずは、よく来る犬種を、1つ書いてみてください。')]
S['iriguchi']=[
 (0,None,['予約の入口','**見直しシート**'],[],'予約の入口、見直しシートの、使い方です。'),
 (0,'table',['今ある入口を','**場所ごとに書く**'],[('w',cell(2,1),'LINE・電話・予約フォーム',.15),('w',cell(3,1),'DMで受付',.55)],'まず、ホームページ、グーグルマップ、インスタのプロフィールに、今ある予約の入口を書きます。'),
 (0,'table',['LINEと電話だけか','**○×をつける**'],[('w',cell(2,2),'×',.2),('w',cell(3,2),'×',.5)],'LINEと電話の、2つだけになっているか、マルかバツをつけます。'),
 (0,'.row:nth-child(2)',['使わない入口は','**外す**'],[('c',chk(1),'',.2),('c',chk(2),'',.45),('c',chk(3),'',.7)],'バツの所は、使わない入口を外して、文章の中の、WEB予約の案内も、書きかえます。'),
 (1,tr(2),['直した日と場所を','**記録する**'],row(2,['1/5','Googleマップ','予約フォーム','LINE・電話','○']),'2ページ目には、直した日と、場所、外した入口、残した入口を書きます。'),
 (0,None,['まずは ホームページから','**見てみる**'],[],'まずは、ホームページから、見てみてください。')]
S['zenkai']=[
 (0,None,['「前回とくらべて」','**お迎えの一言メモ**'],[],'前回とくらべて、お迎えの一言メモの、使い方です。'),
 (0,'table',['型は','**前回は・今日は・次は**'],[('h',tr(1),'',.1),('h2',tr(2),'',.4)],'型は3つです。前回は、今日は、次は。この順番で、ひとつだけ伝えます。'),
 (0,'table',['最後に','**次の時期**'],[('h',tr(3),'',.2)],'最後に、次に見たい時期を伝えます。おすすめは、1か月に、1回です。'),
 (0,'.row:nth-child(2)',['伝えられたら','**印をつける**'],[('c',chk(1),'',.15),('c',chk(2),'',.4),('c',chk(3),'',.65)],'お迎えの前に、前回のカルテを見る。ひとつだけ伝えて、次の時期を伝えたら、印をつけます。'),
 (1,tr(2),['伝えたことを','**1行で書く**'],row(2,['1/6','トイプードル','耳のにおい','すっきり','1か月後']),'2ページ目には、伝えたことを書きます。次のお迎えでは、ここを、前回は、に使います。'),
 (0,None,['まずは 次のお迎えで','**ひとつ伝えてみる**'],[],'まずは、次のお迎えで、ひとつ伝えてみてください。')]
S['kata']=[
 (0,None,['教え方をそろえる','**言い方の型メモ**'],[],'教え方をそろえる、言い方の型メモの、使い方です。'),
 (0,'table',['場面ごとに','**言い方の型を書く**'],[('h',cell(1,1),'',.2)],'まず、場面ごとに、言い方の型を書きます。難しい表現は使わず、1文で言える形にします。'),
 (0,'table',['となりに','**なぜ必要か**'],[('h',cell(1,2),'',.2)],'となりには、なぜ必要かを書きます。言葉だけでなく、理由も一緒に教えるためです。'),
 (0,'table',['空いている所に','**お店の型を足す**'],[('w',cell(2,0),'お迎え',.1),('w',cell(2,1),'今日は〜でした',.35),('w',cell(2,2),'次につなげるため',.65)],'空いている所に、お店でよく使う場面を、足していきます。'),
 (1,tr(2),['教えた日と','**「なぜ」を言えたか**'],row(2,['1/8','◯◯さん','お迎えの一言','○','自分の言葉で']),'2ページ目には、教えた日と、新人さんが、自分の言葉でなぜを言えたかを書きます。'),
 (0,None,['まずは 1つの場面から','**書いてみる**'],[],'まずは、1つの場面から、書いてみてください。')]
S['nikagetsu']=[
 (0,None,['2か月先まで','**予約のまとめ取りメモ**'],[],'2か月先まで、予約のまとめ取りメモの、使い方です。'),
 (0,'.steps',['流れは','**3つだけ**'],[('h','.steps','',.2)],'流れは3つです。お迎えで次の時期を提案。月の初めに、2か月先まで取る。間があいた子には、おうちのケアを伝えます。'),
 (0,'.row:nth-child(2)',['できたら','**印をつける**'],[('c',chk(1),'',.2),('c',chk(2),'',.45),('c',chk(3),'',.7)],'月の初めに、まとめて取れたら、印をつけます。おすすめは、基本、1か月に1回です。'),
 (1,tr(2),['ワンコごとに','**2か月分を1行で**'],row(2,['トイプードル','1/9','2/6','3/6','○']),'2ページ目には、ワンコごとに、今月、来月、再来月の予約を、1行で書きます。'),
 (1,tr(2),['空いている所が','**ひと目で分かる**'],[('h',tr(2),'',.2)],'1行で並べると、まだ取れていない所が、ひと目で分かります。'),
 (0,None,['まずは 来月の初めに','**書いてみる**'],[],'まずは、来月の初めに、書いてみてください。')]
S['tsuzukeru']=[
 (0,None,['7日つづける','**ふりかえりフロー**'],[],'7日つづける、ふりかえりフローの、使い方です。'),
 (0,'.steps',['回すのは','**4つ**'],[('h','.steps','',.2)],'回すのは4つ。やってみる。見る。考える。次へ。'),
 (0,'.row:nth-child(2)',['今の立ち位置を','**書いたら印**'],[('c',chk(1),'',.2),('c',chk(2),'',.45),('c',chk(3),'',.7)],'今日やったこと、今の立ち位置を書いて、次に直す所を、1つだけ決めたら、印をつけます。'),
 (1,tr(2),['1日1行','**書いていく**'],row(2,['1日目','シャンプー','25分','すすぎの順番','○']),'2ページ目は、1日1行です。やってみたこと、今の立ち位置、次に直す所を書きます。'),
 (1,tr(2),['できなかった日も','**丸をぬってOK**'],[('h',cell(2,4),'',.2)],'うまくいかなかった日も、今の立ち位置を書けたら、丸をぬって大丈夫です。'),
 (0,None,['まずは 今日の1頭で','**やってみる**'],[],'まずは、今日の1頭で、やってみてください。')]
def voices(ks):
    from voicevox_core.blocking import Onnxruntime,OpenJtalk,Synthesizer,VoiceModelFile
    V='/tmp/vv/'; s=Synthesizer(Onnxruntime.load_once(filename=V+'voicevox_onnxruntime-linux-x64-1.17.3/lib/libvoicevox_onnxruntime.so.1.17.3'),OpenJtalk(V+'open_jtalk_dic_utf_8-1.11'))
    with VoiceModelFile.open(V+'15.vvm') as m:s.load_voice_model(m)
    for k in ks:
        os.makedirs(f'v/{k}',exist_ok=True)
        for i,sc in enumerate(S[k]):
            t=sc[4]
            for a,b in [('毛','け'),('前肢','ぜんし'),('何分','なんぷん'),('何センチ','なんせんち'),('施術','せじゅつ'),('空いている','あいている'),('貼','は'),('1頭','いっとう'),('例えば','たとえば'),('一番','いちばん')]: t=t.replace(a,b)
            q=s.create_audio_query(t,13); q.speed_scale=1.12; open(f'v/{k}/{i}.wav','wb').write(s.synthesis(q,13))
            print(k,i,''.join(m.text for a in q.accent_phrases for m in a.moras))
HTML="""<!doctype html><meta charset=utf-8><style>%(css)s
@import url('node_modules/@fontsource/klee-one/600.css');
</style><link rel=stylesheet href="node_modules/@fontsource/klee-one/600.css"><style>
html,body{width:1080px;height:1920px;overflow:hidden;background:#24402f}
#lab{position:absolute;top:120px;width:1080px;text-align:center;color:#f6d77a;font-weight:700;font-size:36px}
#card{position:absolute;left:50px;top:210px;width:980px;height:1040px;background:#dfe9e3;border-radius:28px;overflow:hidden}
#cam{position:absolute;left:0;top:0;transform-origin:0 0}.page{display:none;background:#fff}
#cap{position:absolute;top:1310px;width:1080px;text-align:center;color:#fff;font-weight:900;font-size:84px;line-height:1.35}#cap b{color:#f6d77a;font-weight:900}
#ft{position:absolute;top:1640px;width:1080px;text-align:center;color:#cfe0d5;font-size:30px;font-weight:700}
#dots{position:absolute;top:1590px;width:1080px;display:flex;justify-content:center;gap:14px}#dots i{width:14px;height:14px;border-radius:7px;background:#5c7a68}#dots i.o{width:44px;background:#f6d77a}
.hw{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:'Klee One';font-weight:600;color:#1b4fb0;font-size:18px;white-space:nowrap;line-height:1.2}
.ln .hw{justify-content:flex-start;font-size:20px;padding-left:4px}.pb .hw{font-size:30px}.d .hw{font-size:22px}.hw.sm{white-space:normal;font-size:15px;text-align:center}
.ring{position:absolute;border:5px solid #e8562a;border-radius:12px;box-shadow:0 0 0 4px rgba(232,86,42,.18)}
.bx{position:relative}.ck{position:absolute;left:-2px;top:-8px;font-size:44px;color:#e8562a;font-weight:900;line-height:1;font-family:'Klee One'}
#bub{position:absolute;left:24px;right:24px;bottom:22px;background:#24402f;color:#fff;border-radius:22px;padding:18px 24px;text-align:center;box-shadow:0 10px 30px rgba(0,0,0,.3)}#bub small{display:block;font-size:32px;color:#f6d77a;font-weight:700}#bub span{font-size:58px;font-weight:900;line-height:1.25;white-space:nowrap}
</style><div id=lab>LINEのプレゼント｜シートの使い方</div><div id=card><div id=cam>%(pages)s</div><div id=bub></div></div><div id=cap></div><div id=dots></div><div id=ft>%(name)s ｜ 藤原とりみんぐ堂</div>
<script>
const SC=%(sc)s,L=%(L)s,ST=[];let a=0;for(const l of L){ST.push(a);a+=l}
const P=[...document.querySelectorAll('.page')],cam=document.getElementById('cam'),c=x=>Math.max(0,Math.min(1,x)),ez=x=>{x=c(x);return x*x*(3-2*x)};
let ops=[],cams=[],bub=[];
function off(el,pg){const r=el.getBoundingClientRect(),q=pg.getBoundingClientRect();return [r.left-q.left,r.top-q.top,r.width,r.height]}
function setup(){P.forEach(p=>{p.style.display='block'});
 SC.forEach((s,i)=>{const pg=P[s[0]];let z=1040/1123,x=(980-794*z)/2,y=0;
  if(s[1]){const e=pg.querySelector(s[1]);if(!e)throw s[1];const r=off(e,pg);z=1.3;const cy=r[1]+r[3]/2;y=Math.min(0,Math.max(1040-1123*z,520-cy*z));x=(980-794*z)/2}
  if(s[1]&&s[3].length&&s[3].some(o=>o[0]!='p'))y=Math.max(Math.min(y-70,0),1040-1123*z-190);
  cams.push([z,x,y]);
  s[3].forEach(o=>{const e=pg.querySelector(o[1]);if(!e)throw o[1];const t=ST[i]+o[3]*(L[i]-.5);let n,lb='',tx='';const tb=e.closest('table');
   const nz=x=>x.replace(/^（例）/,'').trim();
   if(tb&&e.tagName!='TR'&&e.tagName!='TABLE'){lb=tb.querySelectorAll('th')[[...e.parentNode.children].indexOf(e)].textContent;tx=o[0]=='w'?o[2].trim():nz(e.textContent)}
   else if(e.tagName=='TR'){lb=e.children[0].textContent;tx=e.children[1].innerHTML.split('<br>')[0]}
   else if(o[0]=='c'){lb='できたら ✓';tx=e.parentNode.textContent.replace(/（落ちる所）/,'').replace(/、/g,' ')}
   else if(o[0]=='w'){lb=(e.parentNode.querySelector('b')||{textContent:'週の日付'}).textContent;if(lb=='①')lb='同じ質問';tx=o[2]+(lb=='週の日付'?' の週':'')}
   if(tx.includes('★')&&/　/.test(tx)||tx=='★'){lb='いちばん長い工程';tx='ドライ 40分 ★'}
   if(tx)bub.push({t,e:ST[i]+L[i],lb,tx});
   if(o[0]=='w'){n=document.createElement('div');n.className='hw';if(getComputedStyle(e).position=='static')e.style.position='relative';e.appendChild(n);n.textContent=o[2];if(e.tagName=='TD'&&n.scrollWidth>e.clientWidth)n.classList.add('sm');ops.push({k:'w',n,t,s:o[2],d:Math.min(1.3,.09*o[2].length),i})}
   if(o[0]=='c'){n=document.createElement('div');n.className='ck';n.textContent='✓';e.appendChild(n);ops.push({k:'c',n,t})}
   if(o[0]=='p')ops.push({k:'p',n:e,t});
   if(o[0][0]=='h'){const r=off(e,pg);n=document.createElement('div');n.className='ring';n.style.cssText=`left:${r[0]-7}px;top:${r[1]-7}px;width:${r[2]+14}px;height:${r[3]+14}px`;pg.appendChild(n);ops.push({k:'h',n,t,e:ST[i]+L[i]-(o[0]=='h'&&s[3].some(q=>q[0]=='h2')?(L[i]-.5)*(1-s[3].find(q=>q[0]=='h2')[3])+.5:0)})}
  })});
 document.getElementById('dots').innerHTML=SC.map(()=>'<i></i>').join('')}
let last='';
function setT(T){let i=ST.length-1;while(ST[i]>T+1e-6)i--;const t=T-ST[i],s=SC[i];
 const same=i&&SC[i-1][0]==s[0],k=same?ez(t/.55):1,A=same?cams[i-1]:cams[i],B=cams[i],m=[0,1,2].map(j=>A[j]+(B[j]-A[j])*k);
 let key=i+'|'+m.map(v=>v.toFixed(2));
 P.forEach((p,j)=>p.style.display=j==s[0]?'block':'none');cam.style.transform=`translate(${m[1]}px,${m[2]}px) scale(${m[0]})`;
 const ca=c(t/.25);document.getElementById('cap').innerHTML=s[2].map(x=>x.replace(/\\*\\*(.+)\\*\\*/,'<b>$1</b>')).join('<br>');document.getElementById('cap').style.opacity=ca;key+='|'+ca.toFixed(2);
 document.querySelectorAll('#dots i').forEach((d,j)=>d.className=j==i?'o':'');
 ops.forEach(o=>{if(o.k=='w'){const n=T<o.t?0:Math.ceil(c((T-o.t)/o.d)*o.s.length);o.n.innerHTML=o.s.slice(0,n)+(n<o.s.length?'<span style="opacity:0">'+o.s.slice(n)+'</span>':'');key+=','+n}
  else if(o.k=='c'){const v=c((T-o.t)/.2);o.n.style.opacity=v?1:0;o.n.style.transform=`scale(${1.5-.5*v})`;key+=','+v.toFixed(2)}
  else if(o.k=='p'){const v=T>=o.t;o.n.classList.toggle('on',v);key+=','+v}
  else{const v=T<o.t||T>=o.e?0:c((T-o.t)/.25);o.n.style.opacity=v;key+=','+v.toFixed(2)}});
 let bb=null;bub.forEach(b=>{if(b.t<=T&&T<b.e&&(!bb||b.t>=bb.t))bb=b});const B2=document.getElementById('bub');const bo=bb?c((T-bb.t)/.15):0;B2.style.opacity=bo;if(bb){const w=bb.tx.length;B2.innerHTML=`<small>${bb.lb}</small><span style="font-size:${Math.min(58,Math.floor(880/w))}px">${bb.tx}</span>`}key+='|'+(bb?bb.t+bo.toFixed(2):'');
 const r=key!=last;last=key;return r}
</script>"""
def lens(k):
    L=[]
    for i in range(len(S[k])):
        w=wave.open(f'v/{k}/{i}.wav'); L.append(math.ceil((w.getnframes()/w.getframerate()+(1.3 if i==len(S[k])-1 else .55))*30)/30)
    return L
def render(k,test):
    from playwright.sync_api import sync_playwright
    L=lens(k); T=sum(L); N=round(T*30)
    open(f'{k}.html','w').write(HTML%dict(css=kits.CSS,pages=''.join(kits.page(k,i) for i in range(2)),name=kits.K[k]['name'],sc=json.dumps(S[k],ensure_ascii=False),L=json.dumps(L)))
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--allow-file-access-from-files']); g=b.new_page(viewport={'width':1080,'height':1920}); g.goto(f'file:///home/claude/tk/{k}.html'); g.wait_for_timeout(600); g.evaluate('document.fonts.load("600 20px \'Klee One\'","あ漢1").then(()=>setup())'); g.evaluate('setT(0)'); g.wait_for_timeout(300)
        g.evaluate(f'setT({T-.1})'); g.wait_for_timeout(500)
        if test:
            a=0
            for i,l in enumerate(L): g.evaluate(f'setT({a+l-.1})'); g.wait_for_timeout(150); g.screenshot(path=f'v/{k}/t{i}.png'); a+=l
            subprocess.run(f'ffmpeg -v error -y -i v/{k}/t%d.png -vf scale=280:-2,tile=7x1 -frames:v 1 v/{k}/sheet.png',shell=True)
        else:
            f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','slow','-crf','17','-profile:v','high','-pix_fmt','yuv420p','-vf','scale=in_range=pc:out_range=tv','-g','60',f'v/{k}/vid.mp4'],stdin=subprocess.PIPE); buf=None
            for n in range(N):
                if g.evaluate(f'setT({n/30+.001})') or buf is None: buf=g.screenshot(type='jpeg',quality=96)
                f.stdin.write(buf)
            f.stdin.close(); f.wait(); inp=[];fl=[];a=0;m=len(L)
            for i in range(m): inp+=['-i',f'v/{k}/{i}.wav']; ms=int((a+.2)*1000); a+=L[i]; fl.append(f'[{i+1}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[a{i}]')
            os.makedirs('out',exist_ok=True)
            subprocess.run(['ffmpeg','-v','error','-y','-i',f'v/{k}/vid.mp4']+inp+['-filter_complex',';'.join(fl)+';'+''.join(f'[a{i}]' for i in range(m))+f'amix=inputs={m}:normalize=0,loudnorm=I=-16:TP=-1.5,aresample=48000,apad[o]','-map','0:v','-map','[o]','-t',str(T),'-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart',f'out/{k}_tsukaikata.mp4'],check=True)
        b.close()
    print(k,round(T,1),flush=True)
if __name__=='__main__':
    ks=sys.argv[2:] or list(S)
    if sys.argv[1]=='voice': voices(ks)
    else:
        for k in ks: render(k,sys.argv[1]=='test')
