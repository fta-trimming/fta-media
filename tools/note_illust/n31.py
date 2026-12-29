from lib import *
import sys
def g(x,y,s,b,r=0): return f"<g transform='translate({x},{y}) scale({s}) rotate({r})'>{b}</g>"
W="fill='#fff' stroke='%s' stroke-width='6' stroke-linejoin='round'"%D
def frame(inner=''): return rr(0,0,150,160,10,'#fff')+rr(12,12,126,108,5,L,D,4)+(inner or dog(32,18,.17))
BA=rr(0,0,150,160,10,'#fff')+rr(10,14,62,110,5,'#e4e5e0',D,4)+rr(78,14,62,110,5,L,D,4)+f"<circle cx='41' cy='70' r='22' fill='#a9a39a' stroke='{D}' stroke-width='4' stroke-dasharray='7 4'/><circle cx='109' cy='72' r='17' fill='#8b8e93' stroke='{D}' stroke-width='4'/>"+txt(41,150,'前',20)+txt(109,150,'後',20)
CAL=rr(0,14,150,146,12,'#fff')+f"<path d='M0 52V26a12 12 0 0 1 12-12H138a12 12 0 0 1 12 12V52Z' fill='{M}' stroke='{D}' stroke-width='6'/>"+''.join(f"<rect x='{16+i%4*31}' y='{64+i//4*31}' width='24' height='22' rx='4' fill='{Y if i in(1,6,11) else L}' stroke='{D}' stroke-width='3'/>" for i in range(12))
VOI=f"<path d='M20 8H130a18 18 0 0 1 18 18V96a18 18 0 0 1-18 18H70L36 150V114H20A18 18 0 0 1 2 96V26A18 18 0 0 1 20 8Z' {W}/>"+heart(75,64,.72)
MOV=rr(0,14,150,130,14,'#fff')+dog(20,34,.18)+f"<circle cx='112' cy='112' r='28' fill='{Y}' stroke='{D}' stroke-width='5'/><path d='M104 98l22 14l-22 14Z' fill='{D}'/>"
CER=rr(0,20,150,120,8,'#fffaf0')+f"<path d='M26 52H124M26 74H124M26 96H78' stroke='#a9ada6' stroke-width='7' stroke-linecap='round'/><path d='M100 112l-8 42l20-12l20 12l-8-42Z' fill='#e9897e' stroke='{D}' stroke-width='5'/><circle cx='112' cy='104' r='22' fill='{Y}' stroke='{D}' stroke-width='5'/>"
IC=[BA,CAL,VOI,MOV,CER];NM=['ビフォーアフター','経過の記録','お客様の声','施術の様子','資格・実績'];Q=[('うちの子も、','こう変わる？'),('伸びてきたら、','どうなる？'),('ほかの人は','どう感じてる？'),('お店の中で、','怖がらない？'),('この人に','任せて大丈夫？')]
PH=lambda c=M: rr(0,0,110,200,18,c)+rr(10,22,90,150,6,'#fff',D,4)+f"<circle cx='55' cy='187' r='7' fill='#fff'/>"
LAP=rr(20,0,240,150,12,M)+rr(32,12,216,126,4,'#fff',D,4)+f"<path d='M0 160H280L262 184H18Z' fill='#cfd2cc' stroke='{D}' stroke-width='6' stroke-linejoin='round'/>"
TEL=f"<path d='M10 40Q10 6 90 6T170 40V62H128V44Q90 34 52 44V62H10Z' fill='{M}' stroke='{D}' stroke-width='6' stroke-linejoin='round'/><path d='M44 66H136L160 140H20Z' {W}/><circle cx='90' cy='102' r='24' fill='{Y}' stroke='{D}' stroke-width='5'/>"
DESK=f"<path d='M0 40H190V60H0Z' fill='#b98a5a' stroke='{D}' stroke-width='6'/><path d='M12 60H178V140H12Z' fill='#e2c49d' stroke='{D}' stroke-width='6'/>"
F={}
# 12/31
b=title(['仕上がり写真が答えられるのは、','5つの「大丈夫かな」のうち1つ'])
pos=[(90,310),(480,270),(890,270),(1290,310),(1320,600)]
for i,((x,y),(a,c)) in enumerate(zip(pos,Q)):
    on=i==0
    b+=cloud(x,y,390,170,Y if on else '#fff',(.2 if i<2 else -.6) if i<4 else 3)+txt(x+195,y+75,a,44)+txt(x+195,y+132,c,44)
b+=person(800,620,1.0,M)+dog(1010,790,.42)
b+=g(170,640,1.7,frame())+f"<circle cx='440' cy='660' r='50' fill='{M}' stroke='{D}' stroke-width='6'/><path d='M416 662l18 20l32-40' fill='none' stroke='#fff' stroke-width='12' stroke-linecap='round' stroke-linejoin='round'/>"+txt(300,975,'写真で答えられる',44)
b+=txt(1515,860,'まだ',44,'#777')+txt(1515,915,'答えていない',44,'#777')
b+=rr(80,1060,1640,120,30,D,D)+f"<text x='900' y='1140' font-size='54' font-weight='900' text-anchor='middle' fill='#fff'>ほかの4つには、<tspan fill='{Y}'>ほかの安心材料</tspan>で答える</text>"
F['01']=(1230,b)
b=title(['同じ種類を10枚より、','ちがう種類を1つ足す'])
b+=rr(70,290,770,800,40,'#ecede8','#c3c6c0',5)+rr(960,290,770,800,40,L,M,10)+arrow(855,690,84)
b+=txt(455,372,'仕上がり写真だけ',52,'#666')+txt(1345,372,'5つの種類がそろう',52)
for i in range(10):
    b+=g(110+i%4*176,420+i//4*170,.95,frame())
b+=txt(455,985,'答えているのは',42,'#666')+txt(455,1045,'「どう変わる？」の1つだけ',42,'#666')
for i,(x,y) in enumerate([(1025,420),(1265,420),(1510,420),(1130,690),(1400,690)]):
    b+=g(x,y,1.15,IC[i])+txt(x+86,y+232,NM[i],27)
b+=txt(1345,1045,'5つの「大丈夫かな」に答えられる',40)
F['02']=(1150,b)
b=title(['5つの「大丈夫かな」に、','5つの安心材料が答える'])
for i in range(5):
    y=290+i*196
    b+=rr(70,y,770,172,30,'#fff','#d9dbd2',4)+person(105,y+14,.36,['#8fa89a',M,'#c9a06a','#7f97b0','#b88a9a'][i],['#5b4636','#3b332c','#8a6a4a','#5b4636','#2f2f33'][i])
    b+=f"<path d='M200 {y+92}l34 -14v28Z' fill='{L}' stroke='{D}' stroke-width='4'/>"+rr(230,y+26,585,120,36,L,D,4)+txt(522,y+102,Q[i][0]+Q[i][1],42)
    b+=arrow(865,y+86,70)+rr(970,y,760,172,30,M,D,6)+g(1000,y+14,.9,IC[i])+txt(1190,y+106,NM[i],56,'#fff','start')
b+=txt(80,1320,'写真・動画・声は、飼い主さんのOKをもらってから使います。',42,'#444','start',500)
F['03']=(1375,b)
b=title(['明日からできる、小さな一歩3つ'])
for i in range(3):
    x=70+i*580
    b+=rr(x,190,500,800,40,'#fff7dc' if i==2 else '#fff',M if i==2 else '#d9dbd2',10 if i==2 else 4)+f"<circle cx='{x+250}' cy='260' r='44' fill='{M}'/>"+txt(x+250,280,str(i+1),56,'#fff')
b+=arrow(585,590,50)+arrow(1165,590,50)
for i in range(5):
    x,y=[(100,350),(240,350),(380,350),(170,545),(310,545)][i]
    b+=g(x+20,y,.62,frame() if i==0 else IC[i])+f"<path d='M{x} {y+118}h132l-12 46h-108Z' fill='{Y if i==0 else '#e4e5e0'}' stroke='{D}' stroke-width='5' stroke-linejoin='round'/>"
b+=txt(320,820,'今あるものを',46)+txt(320,878,'5つに分けてみる',46)+txt(320,940,'インスタ・マップに載せたもの',32,'#555',w=500)
b+=rr(700,340,400,100,20,Y)+txt(900,406,'強みの1文',50)+f"<path d='M900 460v60M870 490h60' stroke='{M}' stroke-width='14' stroke-linecap='round'/>"+g(805,535,1.3,CAL)+star(1030,560,34)
b+=txt(900,820,'強みに近いものを',46)+txt(900,878,'1つ足す',46)+txt(900,940,'種類がふえると、安心がふえる',32,'#555',w=500)
b+=g(1290,380,1.05,PH())+f"<path d='M1348 440q-34 0-34 34q0 26 34 62q34-36 34-62q0-34-34-34Z' fill='#e9897e' stroke='{D}' stroke-width='5'/><circle cx='1348' cy='474' r='11' fill='#fff'/>"+g(1430,340,.85,LAP)+g(1500,352,.62,CER)+g(1500,540,1.0,PH(Y))+g(1512,580,.55,MOV)
b+=txt(1480,820,'飼い主さんが',46)+txt(1480,878,'確かめる場所に置く',46)+txt(1480,940,'マップ・インスタ・ホームページ',31,'#555',w=500)
b+=rr(80,1030,1640,120,30,D,D)+f"<text x='900' y='1110' font-size='54' font-weight='900' text-anchor='middle' fill='#fff'>安心材料は「たくさん」より<tspan fill='{Y}'>「ちがう種類」</tspan></text>"
F['04']=(1200,b)
shoot(F,'n1231')
# 1/1
F={}
b=title(['話す人・場所によって、言葉がちがうと','強みが残らない'])
PL=[('プロフィール',g(20,0,.8,PH())),('ホームページ',g(0,20,.55,LAP)),('電話・DM',g(0,20,.85,TEL)),('受付・お迎え',g(0,20,.8,DESK)+g(45,-30,.3,''))]
for c,(x0,bg,st,ws,hd) in enumerate([(70,'#fff','#d9dbd2',['カットが得意','丁寧な施術','みんな上手です','ワンコにやさしい'],'バラバラ'),(930,'#fff7dc',M,['伸びても崩れにくい']*4,'同じ1文')]):
    b+=rr(x0,290,800,1000,40,bg,st,10 if c else 4)+txt(x0+400,365,hd,54,M if c else '#777')
    for i,(n,ic) in enumerate(PL):
        y=400+i*215
        b+=g(x0+50,y+5,.9,ic)+txt(x0+128,y+192,n,30,'#555')
        b+=f"<path d='M{x0+262} {y+88}l40 -16v32Z' fill='{(Y if c else ['#e4e5e0','#dfe6ea','#efe2dc','#e6e0ec'][i])}' stroke='{D if c else '#8d928b'}' stroke-width='5'/>"+rr(x0+300,y+28,460,120,40,Y if c else ['#e4e5e0','#dfe6ea','#efe2dc','#e6e0ec'][i],D if c else '#8d928b',5)+txt(x0+530,y+104,ws[i],48 if len(ws[i])<9 else 46,D if c else '#666')
b+=txt(80,1360,'どこで聞いても同じ1文だと、「こういうお店」と覚えてもらえます。',42,'#444','start',500)
F['01']=(1415,b)
b=title(['お店の言葉を「だから？」で言いかえる'])
BR=f"<rect width='86' height='20' rx='8' fill='#b98a5a' stroke='{D}' stroke-width='5'/>"+''.join(f"<path d='M{8+i*10} 20v18' stroke='{D}' stroke-width='4'/>" for i in range(8))
for i,(w,r1,r2) in enumerate([('カットがうまい','毛量が多い子も、丸く軽く','伸びても形が崩れにくい'),('丁寧に施術する','苦手な子も、休憩をはさんで','最後まで落ち着いて過ごせる'),('お家のケアも伝える','次に来るまで、お家でも','かわいい形が続く')]):
    y=190+i*330
    b+=rr(70,y,560,300,36,'#ecede8','#c3c6c0',5)+person(95,y+60,.55,'#8fa89a',apron='#fff')+rr(225,y+90,385,110,40,'#fff','#8d928b',5)+f"<path d='M227 {y+130}l-34 14l34 14Z' fill='#fff' stroke='#8d928b' stroke-width='5'/>"+txt(418,y+161,w,40,'#666')
    b+=arrow(660,y+185,110)+txt(715,y+130,'だから？',40,M)
    b+=rr(810,y,920,300,36,'#fff7dc' if i==0 else L,M,8)+txt(1700,y+75,r1,44,a='end')+txt(1700,y+135,r2,44,a='end')
    if i==0: b+=dog(860,y+90,.38)+heart(1150,y+225,.9)+star(1250,y+215,26)
    if i==1: b+=f"<ellipse cx='965' cy='{y+262}' rx='125' ry='24' fill='#e9b9a0' stroke='{D}' stroke-width='6'/>"+dog(862,y+80,.36)+txt(1190,y+225,'ふぅ…',44,M)
    if i==2: b+=f"<path d='M835 {y+150}L960 {y+55}L1085 {y+150}' fill='none' stroke='{M}' stroke-width='14' stroke-linejoin='round' stroke-linecap='round'/>"+person(870,y+105,.44,M)+dog(1040,y+130,.28)+g(970,y+190,.7,BR,12)+star(1260,y+215,24)+heart(1340,y+220,.8)
b+=txt(80,1240,'（例）説明用の例です。いちばん多く聞く悩みに答えるものを、1つだけ選びます。',40,'#444','start',500)
F['02']=(1295,b)
b=title(['決めた1文を、全員で同じ言葉にする'])
for i in range(3):
    x=70+i*580
    b+=rr(x,190,500,800,40,'#fff7dc' if i==2 else '#fff',M if i==2 else '#d9dbd2',10 if i==2 else 4)+f"<circle cx='{x+250}' cy='260' r='44' fill='{M}'/>"+txt(x+250,280,str(i+1),56,'#fff')
b+=arrow(585,590,50)+arrow(1165,590,50)
b+=g(200,345,1,f"<g transform='rotate(-3)'>"+rr(0,0,240,170,8,'#fff')+rr(80,-16,80,30,2,Y,D,3)+txt(120,75,'伸びても',40)+txt(120,128,'崩れにくい',40)+"</g>")+g(110,650,2.2,f"<path d='M0 0H190V16H0Z' fill='#b98a5a' stroke='{D}' stroke-width='3'/><path d='M12 16H178V50H12Z' fill='#e2c49d' stroke='{D}' stroke-width='3'/>")+g(330,530,.85,TEL)
for k,(px,c,h) in enumerate([(665,M,'#5b4636'),(795,'#c9a06a','#3b332c'),(925,'#7f97b0','#8a6a4a')]): b+=person(px,515,.62,c,h,apron='#fff')
b+=rr(690,350,420,110,46,Y)+txt(900,420,'「伸びても崩れにくい」',36)+''.join(f"<path d='M{x} 458l14 40l22 -40Z' fill='{Y}' stroke='{D}' stroke-width='5'/>" for x in(715,845,975))+f"<rect x='715' y='448' width='300' height='12' fill='{Y}'/>"
for i,(n,ic) in enumerate(PL):
    x,y=1265+i%2*230,350+i//2*200
    b+=g(x+20,y,.85,ic)+g(x+122,y+6,1,rr(0,0,62,46,8,Y,D,5)+f"<path d='M12 16h38M12 30h26' stroke='{D}' stroke-width='5'/>")+txt(x+92,y+178,n,28,'#555')
for x,a,c,s in[(320,'紙に書いて','見える所に','受付・電話の横'),(900,'営業前に1回ずつ','声に出す','電話で聞かれたつもりで'),(1480,'4つの場所に','同じ1文を置く','どこで見ても、同じ言葉')]:
    b+=txt(x,830,a,48)+txt(x,890,c,48)+txt(x,950,s,34,'#555',w=500)
b+=txt(80,1075,'新人さんは、最初はこの1文をそのまま言えば大丈夫です。',42,'#444','start',500)
F['03']=(1130,b)
b=title(['1文＋仕上がり実例1つで、安心材料になる'])
b+=rr(70,190,440,640,40,'#fff','#d9dbd2',4)+txt(290,270,'強みの1文',52)+rr(105,310,370,190,30,Y)+txt(290,385,'毛量が多い子も',40)+txt(290,450,'伸びても崩れにくい',38)+f"<path d='M250 497l10 50l40 -50Z' fill='{Y}' stroke='{D}' stroke-width='5'/><rect x='248' y='488' width='56' height='12' fill='{Y}'/>"+person(205,560,.62,M,apron='#fff')
b+=f"<path d='M560 510h70M595 475v70' stroke='{M}' stroke-width='16' stroke-linecap='round'/>"
b+=rr(680,190,560,640,40,'#fff','#d9dbd2',4)+txt(960,270,'仕上がり実例',52)
for x,r,n in[(710,-3,'仕上がり'),(970,3,'数週間後')]: b+=g(x,340,1,rr(0,0,240,300,12,'#fff')+rr(16,16,208,200,6,L,D,4)+dog(38,30,.32)+txt(120,270,n,36),r)
b+=txt(960,760,'形が、崩れていない',42,M)
b+=f"<path d='M1280 490h64M1280 530h64' stroke='{M}' stroke-width='16' stroke-linecap='round'/>"
b+=rr(1385,190,345,640,40,'#fff7dc',M,10)+person(1420,330,.75,M)+dog(1560,475,.3)+heart(1640,400,1.3)+txt(1558,720,'このお店なら',42)+txt(1558,780,'大丈夫そう',42)
b+=txt(80,920,'（例）写真は、言葉どおりの子を。飼い主さんのOKをもらってから使います。',40,'#444','start',500)
F['04']=(975,b)
shoot(F,'n0101')
from PIL import Image
for p in('n1231','n0101'):
    s=Image.new('RGB',(1810,1420),'white')
    for i in range(1,5):
        im=Image.open(f'{p}_0{i}.png').convert('RGB');im=im.resize((900,900*im.height//im.width));s.paste(im,((i-1)%2*910,(i-1)//2*715))
    s.save(f'see_{p}.jpg',quality=90)
