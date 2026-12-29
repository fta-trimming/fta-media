from lib import *
F={}
# 図1
b=title(['強みは同じ。言い方を変えると、','うちの子の姿が浮かぶ'])
b+=rr(70,300,770,830,40,'#fff','#d9dbd2',4)+rr(960,300,770,830,40,'#fff7dc',M,10)
b+=rr(120,340,670,112,24,'#e4e5e0','#a9ada6')+txt(455,415,'「カットがうまいです」',56,'#666')
b+=rr(1010,340,670,112,24,Y)+txt(1345,415,'「伸びても形が崩れにくい」',52)
b+=cloud(330,500,440,330,'#f4f5f2',1)+dog(445,525,.5,gray=True)+txt(550,690,'？',150,M)
b+=person(130,680,.95,'#8fa89a')
b+=cloud(1220,500,440,330,'#fff',1)+dog(1335,530,.5)+heart(1290,590,1.0)+star(1610,570,26)
b+=person(1020,680,.95,M,bun=False)
b+=txt(560,1010,'どうなるのか',46,'#666')+txt(560,1070,'想像しにくい',46,'#666')+txt(1450,1010,'うちの子だと',46)+txt(1450,1070,'こうなる！',46)
b+=arrow(855,720,84)+txt(80,1205,'（例）説明用の例です。お店ごとに、自分の強みで言いかえます。',40,'#444','start',500)
F['01']=(1254,b)
# 図2
b=title(['まだ来たことがない飼い主さんには、','どこも同じに見える'])
for i in range(3):
    x=80+i*400; b+=shop(x,400,1.0,'#f1f2ee','#cfd2cc',False)+rr(x+8,300,320,118,18,'#fff','#a9ada6')+txt(x+168,352,'カットが得意',42,'#777')+txt(x+168,402,'丁寧な施術',42,'#777')
b+=rr(1255,268,500,575,36,'#fff7dc',M,10)+shop(1310,400,1.0,'#fffdf4',Y)+rr(1278,296,454,122,18,Y)+txt(1505,348,'苦手な子も休憩しながら',38)+txt(1505,400,'最後まで落ち着いて',38)
b+=dog(1610,690,.25)
b+=f"<rect x='0' y='812' width='1800' height='10' fill='#c9ccc2'/>" if False else ''
b+=person(560,850,.72,M,arm=f"<rect x='150' y='190' width='58' height='96' rx='10' fill='#fff' stroke='{D}' stroke-width='6'/>")+cloud(730,870,420,120,'#fff',1.6)+txt(940,948,'どこも同じ…？',48)
b+=heart(1505,905,1.1)+txt(1505,1000,'ここ、うちの子に合いそう',42)
b+=txt(80,1225,'見ているのは、ホームページやインスタの文と写真だけです。',42,'#444','start',500)
F['02']=(1280,b)
# 図3
b=title(['お店の言葉は「していること」','飼い主さんが知りたいのは','「うちの子がどうなるか」'],2)
sc=lambda x,y,s:f"<g transform='translate({x},{y}) scale({s}) rotate(-30)' fill='none' stroke='{D}' stroke-width='9' stroke-linecap='round'><path d='M0 0L110 46M0 46L110 0'/><circle cx='-20' cy='-6' r='20'/><circle cx='-20' cy='52' r='20'/></g>"
for r,(l1,r1,r2) in enumerate([('「丁寧に施術します」','苦手な子も、休憩をはさんで','最後まで落ち着いて過ごせる'),('「カットがうまいです」','伸びても形が崩れにくく','お家でのお手入れが楽')]):
    y=400+r*430
    b+=rr(70,y,620,400,36,'#ecede8','#c3c6c0',5)+rr(840,y,890,400,36,'#fff7dc' if r else L,M,8)+arrow(715,y+200,90)
    b+=txt(380,y+70,l1,48,'#666')
    b+=f"<rect x='330' y='{y+330}' width='300' height='16' rx='6' fill='#8a8f88' stroke='{D}' stroke-width='5'/>"
    b+=person(130,y+105,.68,'#8fa89a',apron='#fff')+dog(400,y+133,.36,flip=True)+sc(300,y+215,.75)
    b+=txt(1700,y+78,r1,44,a='end')+txt(1700,y+140,r2,44,a='end')
y=400
b+=f"<ellipse cx='1130' cy='{y+345}' rx='215' ry='34' fill='#e9b9a0' stroke='{D}' stroke-width='6'/>"+dog(1015,y+150,.38)+txt(1330,y+225,'ふぅ…',46,M)+heart(1300,y+300,.8)
b+=f"<g transform='translate(1480,{y+185})'><circle cx='90' cy='85' r='78' fill='#fff' stroke='{D}' stroke-width='7'/><path d='M90 85V38M90 85L124 104' stroke='{D}' stroke-width='9' stroke-linecap='round'/></g>"+''
y=830
b+=f"<path d='M880 {y+215}L1010 {y+120}L1140 {y+215}' fill='none' stroke='{M}' stroke-width='14' stroke-linejoin='round' stroke-linecap='round'/>"
b+=person(925,y+165,.55,M)+dog(1130,y+185,.32)+f"<g transform='translate(1050,{y+255}) rotate(12)'><rect width='86' height='20' rx='8' fill='#b98a5a' stroke='{D}' stroke-width='5'/>"+''.join(f"<path d='M{8+i*10} 20v18' stroke='{D}' stroke-width='4'/>" for i in range(8))+"</g>"
b+=star(1400,y+240,34)+star(1480,y+310,22)+heart(1580,y+260,1.0)
b+=txt(80,1315,'（例）飼い主さんの言葉は、カウンセリングで聞いた「なぜ」の中にあります。',40,'#444','start',500)
F['03']=(1370,b)
# 図4
b=title(['明日からできる3つ'])
for i in range(3):
    x=70+i*580
    b+=rr(x,190,500,800,40,'#fff7dc' if i==2 else '#fff',M if i==2 else '#d9dbd2',10 if i==2 else 4)
    b+=f"<circle cx='{x+250}' cy='260' r='44' fill='{M}'/>"+txt(x+250,280,str(i+1),56,'#fff')
b+=arrow(585,590,50)+arrow(1165,590,50)
for k,(t,px,py,rot) in enumerate([('シャンプー',95,360,-6),('接客',350,362,7),('お家のケア',95,620,5)]):
    b+=f"<g transform='translate({px},{py}) rotate({rot})' opacity='.6'>"+rr(0,0,190,90,16,'#e4e5e0','#a9ada6',5)+txt(95,59,t,34,'#777')+"</g>"
b+=f"<g transform='translate(180,480)'>"+rr(0,0,300,120,20,Y,D,8)+txt(150,80,'カット',58)+"</g>"+star(185,485,44)
b+=txt(320,840,'強みを1つだけ選ぶ',50)+txt(320,910,'全部書くと、どれも残らない',34,'#555',w=500)
b+=rr(690,350,300,110,50,L)+txt(840,424,'だから？',56)+f"<path d='M800 460l-20 44l60 -44Z' fill='{L}' stroke='{D}' stroke-width='6'/><rect x='796' y='450' width='46' height='14' fill='{L}'/>"
b+=person(670,520,.6,M)+dog(850,560,.42)+heart(1030,540,.8)
b+=txt(900,840,'「だから？」で言いかえる',38)+txt(900,910,'飼い主さんとワンコは、どうなる？',30,'#555',w=500)
b+=f"<g transform='rotate(-4 1480 550)'>"+rr(1320,350,320,390,14,'#fff')+rr(1345,375,270,280,6,L,D,4)+dog(1375,395,.42)+txt(1480,712,'仕上がり',38)+"</g>"+f"<rect x='1440' y='328' width='80' height='34' fill='{Y}' opacity='.9' transform='rotate(-4 1480 550)'/>"
b+=txt(1480,840,'仕上がり実例を1つ',48)+txt(1480,910,'言葉どおりの子の写真を1枚',34,'#555',w=500)
b+=txt(80,1070,'写真は飼い主さんのOKをもらってから。言葉と写真がそろうと、安心材料になります。',38,'#444','start',500)
F['04']=(1120,b)
shoot(F,'n1228')
