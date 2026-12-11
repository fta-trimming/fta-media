# 12/22 プレゼント1ページ目：集客のつながりの図（藤原さんが 12/12 に送った図の形で、直した流れ）
G='#24402f'; LG='#3d7a55'; Y='#f6d77a'; OR='#f39a1e'; R='#e0412f'; GR='#666'
F="font-family='Noto Sans CJK JP' font-weight='700'"
def bx(x,y,w,h,s,fill='#fff',st=LG,sw=2.5,size=15,col=G,sub=None,r=10):
    o=f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{fill}' stroke='{st}' stroke-width='{sw}'/>"
    if sub:
        return o+f"<text x='{x+w/2}' y='{y+h/2-3}' {F} font-size='{size}' fill='{col}' text-anchor='middle'>{s}</text><text x='{x+w/2}' y='{y+h/2+size}' {F} font-size='{size*.72:.1f}' fill='{GR}' text-anchor='middle'>{sub}</text>"
    return o+f"<text x='{x+w/2}' y='{y+h/2+size*.36}' {F} font-size='{size}' fill='{col}' text-anchor='middle'>{s}</text>"
def ar(pts,col=G,w=2.5,dash=False):
    d=' '.join(('M' if i==0 else 'L')+f'{x},{y}' for i,(x,y) in enumerate(pts)); k=col.strip('#')
    return f"<path d='{d}' fill='none' stroke='{col}' stroke-width='{w}' {'stroke-dasharray=\"7 5\"' if dash else ''} marker-end='url(#a{k})'/>"
def tx(x,y,s,size=13,col=GR,a='middle'): return f"<text x='{x}' y='{y}' {F} font-size='{size}' fill='{col}' text-anchor='{a}'>{s}</text>"
def flow():
    m=''.join(f"<marker id='a{c.strip('#')}' markerWidth='8' markerHeight='8' refX='6' refY='4' orient='auto'><path d='M0,0 L8,4 L0,8z' fill='{c}'/></marker>" for c in (G,LG,OR,R,'#0b7fb3'))
    s=f"<svg viewBox='0 0 680 880' width='100%' xmlns='http://www.w3.org/2000/svg'><defs>{m}</defs>"
    # 上：新規集客
    s+=f"<rect x='0' y='0' width='680' height='380' rx='14' fill='#eef5f0'/>"+tx(16,26,'① 見つける（入口）',15,LG,'start')
    off=[('看板',None),('チラシ','ポスティング'),('新聞折込',None),('タウン誌',None)]
    for i,(a,b) in enumerate(off): s+=bx(14+i*166,40,150,50,a,sub=b,fill='#fafafa',st='#9bb8a6')
    for i in range(4): cx=89+i*166; s+=ar([(cx,90),(cx,124)],G,2.2)
    s+=tx(340,110,'見た人も、スマホで調べる',12,GR)
    s+=f"<rect x='8' y='128' width='664' height='150' rx='14' fill='#fff7dc' stroke='{LG}' stroke-width='3'/>"
    s+=tx(340,156,'② スマホで確かめる（口コミ・仕上がりの写真・料金）',17,G)
    dig=[('Googleマップ','口コミ・写真'),('インスタ','TikTok・YouTube'),('ホームページ','料金・予約'),('SNS広告','検索広告（PPC）')]
    for i,(a,b) in enumerate(dig): s+=bx(20+i*163,172,150,56,a,sub=b)
    s+=tx(340,262,'広告やSNSで知った人も、ここで確かめてから予約する',12,GR)
    s+=ar([(340,278),(340,306)],G,3)
    s+=bx(240,308,200,52,'③ 予約・はじめて来店',fill='#fff',st=G,sw=3,size=16)
    s+=bx(20,300,130,60,'紹介',fill='#29b6f6',st='#29b6f6',col='#fff',size=20)
    s+=ar([(150,330),(236,334)],G,2.5)
    # 下：お店
    s+=f"<rect x='0' y='396' width='680' height='380' rx='14' fill='{OR}'/>"+tx(16,422,'お店（リピート）',15,'#fff','start')
    s+=ar([(340,360),(340,436)],G,3.5)
    s+=bx(200,438,280,66,'④ 2回目につなぐ',fill='#fff7dc',st=R,sw=4,size=20,col=R,sub='次回予約・お迎えのトーク・カルテ')
    s+=f"<rect x='380' y='424' width='100' height='22' rx='11' fill='{R}'/>"+tx(430,440,'いちばん大事',12,'#fff')
    # トーク ← スタッフ教育 ← 経営者の仕組み
    s+=bx(14,450,140,44,'トーク',fill='#e8f2ec',st='none',size=16)+ar([(154,472),(196,472)],G,2.5)
    s+=bx(14,512,140,44,'スタッフ教育',fill='#e8f2ec',st='none',size=15)+ar([(84,512),(84,498)],G,2.2)
    s+=bx(14,574,140,44,'経営者の仕組み',fill='#e8f2ec',st='none',size=14)+ar([(84,574),(84,560)],G,2.2)
    s+=ar([(340,504),(340,600)],G,3.5)
    s+=bx(240,602,200,60,'⑤ 通い続ける',fill='#fff',st=G,sw=3,size=19)
    # 単価アップ・来店サイクル
    s+=bx(200,530,120,40,'単価アップ',fill='#e8f2ec',st='none',size=14)+ar([(290,570),(310,598)],G,2)
    s+=bx(360,530,140,40,'来店サイクル短縮',fill='#e8f2ec',st='none',size=13)+ar([(400,570),(372,598)],G,2)
    s+=bx(520,500,146,40,'スタイル提案',fill='#e8f2ec',st='none',size=13)+bx(520,548,146,40,'スタイルブック',fill='#e8f2ec',st='none',size=13)
    s+=ar([(520,520),(326,540)],G,1.8)+ar([(560,548),(560,544)],G,1.5)
    s+=bx(14,640,140,44,'モニター・POP',fill='#e8f2ec',st='none',size=13)+ar([(154,650),(236,610)],G,1.8)
    s+=bx(470,610,196,60,'メール・DM・LINE・SNS',fill='#e8f2ec',st='none',size=12,sub='次の時期のお知らせ')+ar([(470,640),(444,636)],G,2)
    # 紹介・口コミの輪
    s+=bx(250,700,180,52,'紹介・口コミ',fill='#29b6f6',st='#29b6f6',col='#fff',size=17)
    s+=ar([(340,662),(340,696)],G,3)
    s+=ar([(430,726),(674,726),(674,240),(676,240)],'#0b7fb3',3.5,True)
    s+=ar([(250,726),(4,726),(4,330),(16,330)],'#0b7fb3',3.5,True)
    s+=f"<rect x='488' y='700' width='150' height='22' rx='11' fill='#0b7fb3'/>"+tx(563,716,'次の新規の入口へ',12,'#fff')
    # 失客
    s+=bx(150,796,150,52,'失客',fill='#6b3fa0',st='#6b3fa0',col='#fff',size=18)
    s+=bx(390,796,220,52,'DM・LINE・SNSで呼び戻す',fill='#fff',st='#6b3fa0',size=13,col='#6b3fa0')
    s+=ar([(300,822),(386,822)],'#6b3fa0' if False else R,2.5)
    s+=ar([(500,796),(500,770)],R,2.5,True)+tx(130,782,'④のトークで防ぐ',12,'#fff','start') if False else ar([(500,796),(470,778)],R,2.5,True)
    s+=tx(225,868,'④のトークで防ぐ',12,GR)+tx(500,868,'お店へもどってもらう',12,GR)
    return s+"</svg>"
if __name__=='__main__':
    open('/tmp/flow.html','w').write(f"<html><body style='margin:0;width:680px;background:#fff'>{flow()}</body></html>")
