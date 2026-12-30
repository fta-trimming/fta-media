# 1/4 の週の生産性リールの投稿文・DM（12/30 の係）。python3 mk.py → <日付>.json
import json, os
H = os.path.dirname(os.path.abspath(__file__))
LINE = 'https://lin.ee/sBcMMtSJ'
GIFT = 'https://cdn.jsdelivr.net/gh/fta-trimming/fta-media@gift/gift/{d}/{f}'
TAGS = {'staff': '#トリミングサロン経営\n#サロン経営 #トリマー\n#トリミングサロン #トリマー育成\n#新人トリマー',
        'new': '#トリミングサロン経営\n#サロン経営 #トリマー\n#トリミングサロン #サロン集客\n#新規集客',
        'repeat': '#トリミングサロン経営\n#サロン経営 #トリマー\n#トリミングサロン #リピート\n#サロン集客',
        'num': '#トリミングサロン経営\n#サロン経営 #トリマー\n#トリミングサロン #サロンの数字\n#生産性向上'}
P = {}
P['2027-01-04'] = dict(id='2027-01-04_reel', cat='staff', kind='reel', kw='順番', kv=['順番', 'じゅんばん', 'ジュンバン', 'じゅん番'], word='ルーティン',
 gname='迷わない アタッチメントの順番メモ', gn2='「迷わない\n　 アタッチメントの順番メモ」を', file='junban_kit_line.pdf',
 title='リール「毎回「次はどこ？」… 順番を1つに決めて教える」（AIの声・動くイラスト）', first='毎回「次はどこ？」…',
 body='順番を1つに決めて教える。\n\nーーーーー\n\nアタッチメントをかける順番が\nその日によって変わると、\n毎回「次はどこ？」と\n考える時間が生まれます。\n\n順番を1つに決めておくと、\n考えずに手が動きます。\n\nたとえば、テディベアの顔。\n頭 → サイド → あごの下のサイド\n→ マズルの上 → あごの下\n→ 目のまわり → 鼻のまわり。\nうちのお店では、この順番です。\n\n新人さんには、この順番を\n「ルーティン」\n（毎回同じ流れ）として教えます。\n\nーーーーー\n\n✅ お店の順番を、1つに決めて書く\n✅ 新人さんも、紙を見ながら同じ順番で',
 source='ideas/2026-12-24_jv0222（2/22 から前に出した）・sns/settings cutReelFlow1117b（藤原さんのテディベアの顔の手順）', hook=('IMG_4846.mov', 16.0, 'スタッフ（マスク・横向き）が白いトイプードルの頭にバリカンをかけている場面（11/29 IMG_4846）', '手元'))
P['2027-01-05'] = dict(id='2027-01-05_biz_reel', cat='new', kind='reel', kw='入口', kv=['入口', 'いりぐち', 'イリグチ', '入り口', 'いり口'], word='導線',
 gname='予約の入口 見直しシート', gn2='「予約の入口\n　 見直しシート」を', file='iriguchi_kit_line.pdf',
 title='リール「予約の入口、多すぎない？ LINEと電話の2つにしぼる」（AIの声・動くイラスト）', first='予約の入口、多すぎない？',
 body='LINEと電話の、2つにしぼる。\n\nーーーーー\n\nWEB予約、空き情報、問い合わせのフォーム。\n入口がたくさんあると、\n飼い主さんは、どれを押せばいいか迷います。\n\nうちのお店では、ホームページの\n予約の入口を、LINEと電話の\n2つだけにしました。\n\nWEB予約や空き情報のボタンは外し、\n文章の中の「WEB予約」の案内も\nLINEと電話に書きかえました。\n\n予約までの「導線」\n（飼い主さんが進む道すじ）を\n1本にします。\n\nーーーーー\n\n✅ ホームページ・Googleマップ・\n　 インスタのプロフィールの入口を見る\n✅ 使わない入口は外す',
 source='sns/settings salonSiteLineOnly1120（OLLIE MAGIC のホームページの予約を LINE と電話だけにした）・sns/weeklyFrame1209 w0104Fixed', hook=('IMG_3752.mp4', 2.0, 'パソコンで予約の画面を開いて入力している手元（10/22 IMG_3752・顔は写っていない）', '手元'))
P['2027-01-06'] = dict(id='2027-01-06_reel', cat='repeat', kind='reel', kw='前回', kv=['前回', 'ぜんかい', 'ゼンカイ', '前かい'], word='ターンオーバー',
 gname='「前回とくらべて」お迎えの一言メモ', gn2='「「前回とくらべて」\n　 お迎えの一言メモ」を', file='zenkai_kit_line.pdf',
 title='リール「お迎えの一言、毎回同じ？ 前回とくらべてをひとつ伝える」（AIの声・動くイラスト）', first='お迎えの一言、毎回同じ？',
 body='「前回とくらべて」を、ひとつ伝える。\n\nーーーーー\n\nお迎えのとき、\n「今日もかわいくなりました」\nだけで終わっていませんか。\n\n今日の皮膚や毛の様子を、\n前回とくらべて、ひとつだけ伝えます。\n（例）前回は乾燥していました。\n　　　今日は、しっとりしています。\n\nそこから、次に見たい時期につなげます。\nうちのお店のおすすめは、1か月に1回。\n\nワンコのお肌の「ターンオーバー」\n（生まれ変わり）は約3週間。\n「前回は・今日は」の型にすれば、\n新人さんも同じように伝えられます。\n\nーーーーー\n\n✅ お迎えの前に、前回のカルテを見る\n✅ 前回は〜、今日は〜、次は〜',
 source='ideas/2026-12-10_jv0208（2/8 から前に出した）・ideas/2026-10-25_askmvmykp5a（ターンオーバー3週間・1か月に1回）', hook=('IMG_3702.mp4', 20.0, 'お迎えのとき、スタッフ（マスク）がワンコを飼い主さん（後ろ姿）に渡す受付の場面（10/22 IMG_3702・12/1 とは別の区間）', 'お店の場面'))
P['2027-01-08'] = dict(id='2027-01-08_reel', cat='staff', kind='reel', kw='型', kv=['型', 'かた', 'カタ'], word='標準化',
 gname='教え方をそろえる 言い方の型メモ', gn2='「教え方をそろえる\n　 言い方の型メモ」を', file='kata_kit_line.pdf',
 title='リール「先輩によって、言うことが違う… 言い方の型をそろえる」（AIの声・動くイラスト）', first='先輩によって、言うことが違う…',
 body='言い方の型を、そろえる。\n\nーーーーー\n\n先輩によって、言うことが違う。\n新人さんは、\nどれが正しいのか迷います。\n\nうちのお店では、難しい表現を使わず、\nシンプルに言える型を\nマニュアルにしています。\n\nたとえば、次の予約。\n「スタイルを保つには、\n　1か月に1回がおすすめです」\nこの一言を、みんな同じ言い方に。\n\nただ、言葉だけ覚えても続きません。\nなぜ必要かまで教える。\nこれが「標準化」\n（誰が教えても同じにすること）。\n\nーーーーー\n\n✅ 1文で言える型にする\n✅ 「なぜ必要か」もセットで教える',
 source='ideas/2026-10-14_oshie03・ideas/2026-10-25_askmvmykp5a（藤原さんの答え：シンプルに言える型をマニュアルに・必要性まで指導）', hook=('IMG_4837.mov', 20.0, '泡シャンプーで洗っている手元（11/29 IMG_4837・顔は写っていない）', '手元'))
P['2027-01-09'] = dict(id='2027-01-09_biz_reel', cat='repeat', kind='reel', kw='2か月', kv=['2か月', '二か月', '2ヶ月', '２か月', 'にかげつ', 'ニカゲツ', '2カ月'], word='先行予約',
 gname='2か月先まで 予約のまとめ取りメモ', gn2='「2か月先まで\n　 予約のまとめ取りメモ」を', file='nikagetsu_kit_line.pdf',
 title='リール「予約、毎回その場で探してる？ 月初めに2か月先までまとめて取る」（AIの声・動くイラスト）', first='予約、毎回その場で探してる？',
 body='月初めに、2か月先までまとめて取る。\n\nーーーーー\n\n予約を、来店のたびに\nその場で探していると、\n先の予定が見えにくくなります。\n\nうちのお店では、\n2か月先までの予約を、\n月の初めにまとめて取っています。\n\nおすすめは、1か月に1回。\n間があきすぎると、\n頭の毛が割れたり、毛玉になったりします。\n\nこれが「先行予約」\n（先の予約を、先に取っておくこと）。\nお迎えのときは、次の時期を\nその場で提案します。\n\nーーーーー\n\n✅ 月の初めに、2か月先まで取る\n✅ お迎えで、次の時期をその場で提案',
 source='ideas/2026-10-25_askmvmykp5a（藤原さんの答え：2カ月前予約を月初めに一斉に取る・1か月に1回・毛が割れる／毛玉）', hook=('IMG_3649.mp4', 0.5, 'OLLIE MAGIC の店内（受付の前の棚・人は写っていない）（10/25 IMG_3649）', 'お店の場面'),
 remakeOf='ideas/2026-10-25_askmvmykp5a（11/30 の週に使ったネタ）', angle='お店側が月初めに2か月先までまとめて取る話（1/2 の「次はこの週」とは題・絵・例を変えた）')
P['2027-01-07'] = dict(id='2027-01-07_biz_reel', cat='num', kind='reel', kw='つづける', kv=['つづける', '続ける', 'ツヅケル', '続けける'], word='PDCA',
 gname='7日つづける ふりかえりフロー', gn2='「7日つづける\n　 ふりかえりフロー」を', file='tsuzukeru_kit_line.pdf', gdir='2027-01-pdca',
 title='リール「「できた」で終わると、そこで止まる」（AIの声）', first='「できた」で終わると、そこで止まる。',
 body='ーーーーー\n\nなわとびで20回とべた。\nそこでやめたら、ずっと20回のまま。\n\nとべても、とべなくても、\nまず「今の回数」を見る。\n\n① やってみる\n② 見る（今の立ち位置）\n③ どうしたら良くなるか考える\n④ 次にためす\n\nこれがPDCA、つまり「継続的改善」\n（よくすることを、ずっと続けること）。\n\nーーーーー\n\n✅ 今日の時間・できたことを1つ見る\n✅ 次に直すところを1つだけ決める\n✅ 失敗した日も、今の場所が分かれば前進\n\n（数字の例はたとえです）',
 source='ideas/2026-12-24_pdca（12/24 8:36 藤原さんのネタ・mustUse）', hook=('12/23 シュナウザーの元動画 src.mov', 89.5, '仕上がった顔（アゴの後）', '仕上がった顔'))
for d, p in P.items():
    gd = p.get('gdir', d); pdf = GIFT.format(d=gd, f=p['file'])
    gift = f"🎁{p['gn2']}\nプレゼント中\n\nコメントで「{p['kw']}」と\n書いてください\n\n→DMでシートをお送りします\n\n⚠ ストーリーズへの返信ではなく、\nリールのコメント欄に"
    head = p['first'] + '\n\n' if not p['body'].startswith('ーー') else p['first'] + '\n\n'
    text = f"{head}{p['body']}\n\nーーーーー\n\n{gift}\n\nーーーーー\n\n💾 保存して見返してね\n\n.\n.\n.\n{TAGS[p['cat']]}\n\nVOICEVOX:青山龍星"
    dm = ("藤原です。コメントしてくださって、ありがとうございます。\n毎日たくさんのワンコを仕上げているトリマーさんの、少しでも助けになればうれしいです❣️\n\n"
          f"「{p['gname']}」をお届けします🎁\n▼下のボタンから開けます。保存して、何度でも見返してください。\n\n"
          f"📩 公式LINE「藤原とりみんぐ堂」で「{p['kw']}」と送ると、このシートの使い方動画が届きます。60分のアタッチメントセミナー動画もお届けしています。\n\n▼シートを開く\n{pdf}\n\n▼LINEで動画を見る\n{LINE}")
    o = dict(account='fta', week='2027-01-04', date=d, time='18:00', platform='reel', kind='reel', cat=p['cat'], status='ready', needOk=True, manual=False,
             title=p['title'], firstLine=p['first'], text=text, captionFormatted=True, captionFormattedText=text,
             keyword=p['kw'], keywordVariants=p['kv'], lineKeyword=p['kw'], expertWord=p['word'], factSource=p['source'],
             giftName=p['gname'], giftPdfUrl=pdf, dmUrl=pdf, dmText=dm,
             dmPreview=dict(buttons=[dict(label='シートを開く', url=pdf), dict(label='LINEで動画を見る', url=LINE)],
                            keywords=p['kv'] + [p['gname'], 'やってみる', 'やってみ', 'ほしい', '欲しい', 'ください', '下さい', 'お願いします'], openingDm=False, text=dm),
             firstComment=f"🎁「{p['kw']}」とコメントで、{p['gname']}をDMでお送りします", giftVia='dm_direct1222',
             lineVideo1222=f"LINE（藤原とりみんぐ堂）で「{p['kw']}」→使い方動画＋シート（gift/video/{p['file'].replace('_kit_line.pdf','')}_tsukaikata.mp4）",
             voice='VOICEVOX:青山龍星', subtitles=False, subtitleOff=True, threadsSame=False, thumbnailOffset=1000,
             hookClip=dict(file=p['hook'][0], start=p['hook'][1], what=p['hook'][2], type=p['hook'][3]), hookFootage=f"{p['hook'][0]} {p['hook'][1]}秒〜（{p['hook'][2]}）",
             madeBy='12/30 水曜の「来週の分を先に作る」係', reserveNote='この係は予約しない。チャットで「来週の分を予約して」のあと、チャットのジャービスが予約する')
    if p.get('remakeOf'): o['remakeOf'] = p['remakeOf']; o['angle'] = p['angle']
    json.dump(o, open(os.path.join(H, f'{d}.json'), 'w'), ensure_ascii=False, indent=1)
    print(d, len(text))
