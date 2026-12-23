# 12/28 の週の生産性リール6本＋v6・カット中心の座学2本の、司令室 posts の中身（投稿文・DM）をまとめて作る。
# 12/23 の「来週の分を先に作る」係が作成。使い方: python3 posts_w1228.py > posts_w1228.json
import json
TAGS_IKU = "#トリミングサロン経営\n#サロン経営 #トリマー\n#トリミングサロン #トリマー育成\n#新人トリマー"
TAGS_BIZ = "#トリミングサロン経営\n#サロン経営 #トリマー\n#トリミングサロン #サロン集客\n#トリミングサロン集客"
TAGS_NUM = "#トリミングサロン経営\n#サロン経営 #トリマー\n#トリミングサロン #サロンの数字\n#生産性向上"
def gift(name, kw):
    a, b = name.split(' ', 1)
    return (f"🎁「{a}\n　 {b}」を\nプレゼント中\n\nコメントで「{kw}」と\n書いてください\n\n→DMでシートをお送りします\n\n"
            "⚠ ストーリーズへの返信ではなく、\nリールのコメント欄に")
def cap(first, body, name, kw, tags):
    return f"{first}\n\n{body}\n\nーーーーー\n\n{gift(name, kw)}\n\nーーーーー\n\n💾 保存して見返してね\n\n.\n.\n.\n{tags}\n\nVOICEVOX:青山龍星"
P = {}
P['2026-12-28_reel'] = dict(date='2026-12-28', cat='staff', kw='カルテ', variants=['カルテ', 'かるて'], word='属人化',
  gname='次の人が迷わない カルテの書き方メモ', file='karte_kit', title='リール「カルテに「揃える」だけ… 基準・何cm・なぜを書く」（AIの声）',
  first='カルテに「揃える」だけ…', src='ネタ帳 ideas/2026-12-23_fj_karte（12/23 藤原さんのネタ・「来週の育成の日に入れる」）', tags=TAGS_IKU,
  body="次の人が、迷います。\n\nーーーーー\n\n耳のカットで「揃える」「フチ」だけ。\n次の人は、どれだけ切ればいいか\n分かりません。\n\n書いた本人も、その時の感覚なので\n次の時には忘れています。\nこれが「属人化」\n（その人しか分からない状態）。\n\nーーーーー\n\n✅ 基準を決めて、何cmかまで書く\n　 例：あごのラインを基準に、\n　 あごより1cm上\n✅ なぜ、も書く\n　 例：お手入れが難しく\n　 なってきたので短く\n\nなぜが分かると、\n飼い主さんの気持ちが分かり、\nカットの質も上がります。")
P['2026-12-29_biz_reel'] = dict(date='2026-12-29', cat='new', kw='1文', variants=['1文', '一文', 'いちぶん', '１文'], word='ベネフィット',
  gname='強みを飼い主さんの言葉にする 1文シート', file='hitobun_kit', title='リール「うちの強み、伝わってない… 飼い主さんの言葉で1文に」（AIの声）',
  first='うちの強み、伝わってない…', src='posts/2026-10-25_instagram_carousel2（ウリはひとつに絞る）・2026-10-22_reel（強み＝シャンプーの仕上がり）', tags=TAGS_BIZ,
  remakeOf='2026-10-25_instagram_carousel2', angle='飼い主さん側から見る／一言の言い切りにしぼる（題・1行目・例を変えた）',
  body="飼い主さんの言葉で、\n1文にします。\n\nーーーーー\n\n一人で回していると、\nインスタもマップもホームページも、\n全部は頑張れません。\n\nだから、まずは\nいちばん喜ばれている悩みを、ひとつ。\n\nーーーーー\n\n✅「（悩み）の子に、（強み）で、\n　（良いこと）を」の1文にする\n✅ 仕上がりを、同じ角度・同じ光で\n　 3例そろえる\n✅ 媒体はひとつ。マップの写真・料金・\n　 予約の入口を最新に\n\n強みを「ベネフィット」、\nつまり飼い主さんにとって\n良いことに言いかえます。")
P['2026-12-30_reel'] = dict(date='2026-12-30', cat='tech', kw='手直し', variants=['手直し', 'てなおし', 'テナオシ', '手なおし'], word='再現性',
  gname='手直しを減らす 仕上げ前の最終チェック表', file='tenaoshi_kit', title='リール「仕上げたのに、あとから手直し… 毛が落ちる下で出る」（AIの声）',
  first='仕上げたのに、あとから手直し…', src='ネタ帳 ideas/2026-11-05_askmw376vih（藤原さんの答え：手直しは毛が落ちる下の部分）', tags=TAGS_IKU,
  body="手直しは、\n毛が落ちる下の部分で出ます。\n\nーーーーー\n\nコームで、うまく毛を\n引き出せていないと、\n落ちてくる部分で毛が揃いきらず、\nあとから飛び出してきます。\n\nーーーーー\n\n✅ 最後に毛が落ち着く所\n　（落ちる所）を意識して切る\n✅ コームで、しっかり引き出す\n✅ 上げた毛を落ち着かせてから、\n　 最終チェック\n\n仕上がりの崩れが無くなり、\n「再現性」（何度やっても\n同じ仕上がりになること）が\n上がります。")
P['2026-12-31_biz_reel'] = dict(date='2026-12-31', cat='num', kw='1週間', variants=['1週間', '一週間', 'いっしゅうかん', '１週間'], word='ボトルネック',
  gname='1週間 施術時間メモ', file='isshukan_kit', title='リール「予約は埋まっているのに… 1日1頭で1年180万円」（AIの声）',
  first='予約は埋まっているのに…', src='posts/2026-10-08_instagram（売上の構造・1日1頭で年180万円の例）', tags=TAGS_NUM,
  remakeOf='2026-10-08_instagram', angle='一言の言い切りにしぼる（1日1頭）・数字を1行1つの計算に（題・1行目・見せ方を変えた）',
  body="月末に、残らない。\n\nーーーーー\n\nそれは、頑張りが足りないのではなく、\n売上のしくみの問題かもしれません。\n\n1日1頭 × 25日 ＝ 25頭\n25頭 × 6,000円 ＝ 15万円\n15万円 × 12か月 ＝ 180万円\n（例）1頭6,000円・月25日・スタッフ1人\n\nーーーーー\n\n✅ まずは1週間、\n　 1頭ごとの施術時間を書く\n✅ いちばん長い工程に ★\n\nそこが「ボトルネック」、\nつまり詰まり所\n（全体の流れを止めている工程）。\n見直しの出発点です。")
P['2027-01-01_reel'] = dict(date='2027-01-01', cat='staff', kw='合う人', variants=['合う人', 'あうひと', 'アウヒト', '合うひと'], word='離職率',
  gname='合う人を 言葉にするシート', file='auhito_kit', title='リール「すぐ辞めてしまうのは… 合う・合わないがある」（AIの声）',
  first='すぐ辞めてしまうのは、新人さんのせい？', src='ネタ帳 ideas/2026-10-25_kankyo（藤原さんのメモ：環境・合う合わない・採用）', tags=TAGS_IKU,
  body="合う・合わないが、あります。\n\nーーーーー\n\n同じ人でも、環境で変わります。\n環境に流される人。\n環境で進化する人。\n環境に埋もれる人。\n\n個人店は、1人か2人から選ぶしかない。\n人手不足が重なると、\nとりあえず採用してしまう。\nそれが「離職率」\n（辞めていく人の割合）を\n高めることもあります。\n\nーーーーー\n\n✅ 採用の前に、\n　 大事にしていること・合う人・\n　 合わない人を3行で書く\n✅ 求人と面接で、同じものを使う")
P['2027-01-02_biz_reel'] = dict(date='2027-01-02', cat='repeat', kw='カレンダー', variants=['カレンダー', 'かれんだー', 'カレンダ'], word='平準化',
  gname='次はこの週 予約カレンダー', file='yoyaku_kit', title='リール「来月の予約表、真っ白… 次はこの週をお帰りに伝える」（AIの声）',
  first='来月の予約表、真っ白…', src='ネタ帳 ideas/2026-12-03_jv0104（セミナー4章）・posts/2026-12-26_biz_reel（おすすめの来店周期1か月）', tags=TAGS_BIZ,
  body="お帰りのときに、\n「次はこの週」を伝えます。\n\nーーーーー\n\n先の予約が見えないと、\n休みもシフトも決めにくい。\n\nーーーーー\n\n✅ お帰りのときに、次に来る週を伝える\n　（おすすめは1か月に1回）\n✅ カレンダーに「次はこの週」の印\n\n来店の間隔がそろうと、\n予約表の先が埋まり、\n「平準化」（忙しさを毎週ならすこと）\nができます。\nお店が、落ち着きます。")
def dm(name, kw, pdf):
    t = f"コメントありがとうございます！\n「{name.replace(' ', ' ')}」をお届けします🎁\n▼下のボタンから開けます。保存して、何度でも見返してください。"
    return t, {'buttons': [{'label': 'シートを開く', 'url': pdf}], 'keywords': [], 'openingDm': False, 'text': t}
out = {}
for pid, p in P.items():
    pdf = f"https://cdn.jsdelivr.net/gh/fta-trimming/fta-media@gift/gift/{p['date']}/{p['file']}.pdf"
    name = p['gname'].replace('合う人を 言葉に', '合う人を言葉に')
    text = cap(p['first'], p['body'], p['gname'], p['kw'], p['tags']).replace('合う人を\n　 言葉にするシート', '合う人を\n　 言葉にするシート')
    t, prev = dm(name, p['kw'], pdf)
    prev['keywords'] = p['variants'] + [name, 'やってみる', 'やってみ', 'ほしい', '欲しい', 'ください', '下さい', 'お願いします']
    d = dict(account='fta', week='2026-12-28', date=p['date'], time='18:00', platform='reel', kind='reel', cat=p['cat'], status='ready', needOk=True, manual=False,
             title=p['title'], firstLine=p['first'], text=text, captionFormatted=True, captionFormattedText=text,
             keyword=p['kw'], keywordVariants=p['variants'], lineKeyword=p['kw'], expertWord=p['word'], factSource=p['src'],
             giftName=name, giftPdfUrl=pdf, giftFiles=[{'kind': 'pdf', 'name': p['file'] + '.pdf', 'ghPath': f"gift/{p['date']}/{p['file']}.pdf", 'pub': pdf}],
             dmText=t + f"\n\n▼シートを開く\n{pdf}", dmPreview=prev, dmUrl=pdf,
             firstComment=f"🎁「{p['kw']}」とコメントで、{name}をDMでお送りします",
             giftVia='dm_direct1222', lineDone=False,
             giftNote1223='12/22 藤原さんの決定（directGift1222：コメント→DMですぐシート）の形で作った。LINEのボタン・LINEの合言葉は、どのLINEを使うか藤原さんに確かめてから足す（係の指示文は「藤原アタッチメント塾（@622delgk）」だが、12/21 にそのLINEは「F grooming SHOP」に変わったため）。',
             voice='VOICEVOX:青山龍星', subtitles=False, subtitleOff=True, threadsSame=False,
             madeBy='12/23 水曜の「来週の分を先に作る」係', tool='tools/salon_tiktok/make_w1228.py → build_fta.py（プレゼント gift_w1228.py・文 posts_w1228.py）')
    if p.get('remakeOf'): d['remakeOf'] = p['remakeOf']; d['angle'] = p['angle']
    out[pid] = d
print(json.dumps(out, ensure_ascii=False, indent=1))
