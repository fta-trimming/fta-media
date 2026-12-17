import os
from PIL import Image, ImageDraw, ImageFont
BK='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'; BD='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'; MD='/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc'
F=lambda p,s: ImageFont.truetype(p,s,index=0)
W,H=2480,3508
CREAM=(243,237,227); BROWN=(35,26,23); YEL=(246,215,122); WHITE=(255,255,255); RED=(214,52,52); GREY=(110,92,80)
def tw(d,t,f): return d.textbbox((0,0),t,font=f)[2]
def head(d,title,sub):
    d.rectangle((0,0,W,360),fill=BROWN); d.text((140,70),title,font=F(BK,116),fill=WHITE); d.text((140,230),sub,font=F(BD,58),fill=YEL)
def foot(d,n): d.text((140,H-150),'藤原直英｜アタッチメントで９０％作るカット  @naohide_fujiwara   '+n,font=F(MD,44),fill=(120,100,90))
def photo(p,path,x,y,cw,ch,lab,col,tc,cy=0.5):
    m=Image.open(path).convert('RGB'); iw,ih=m.size; r=cw/ch
    if iw/ih>r: nw=int(ih*r); m=m.crop(((iw-nw)//2,0,(iw-nw)//2+nw,ih))
    else: nh=int(iw/r); top=int((ih-nh)*cy); m=m.crop((0,top,iw,top+nh))
    m=m.resize((cw,ch),Image.LANCZOS); mk=Image.new('L',(cw,ch),0); ImageDraw.Draw(mk).rounded_rectangle((0,0,cw,ch),40,fill=255); p.paste(m,(x,y),mk)
    d=ImageDraw.Draw(p); f=F(BK,56); w=tw(d,lab,f)+70
    d.rounded_rectangle((x+(cw-w)//2,y-50,x+(cw+w)//2,y+40),30,fill=col); d.text((x+(cw-w)//2+35,y-45),lab,font=f,fill=tc)
p1=Image.new('RGB',(W,H),CREAM); d=ImageDraw.Draw(p1)
head(d,'ポメラニアンのアンダーライン','刈り方シート ①切る順番とポイント（ハサミ）')
rows=[('①','後ろ','上側を整える','座骨端（ざこったん＝お尻の骨の出っぱり）より上','外側はゆるやかなアーチ'),
      ('②','後ろ','内側を丸く','毛を手前にかき出し、真ん中から飛節へ','反対側も同じように'),
      ('③','横','アンダーライン','目線を下げ、アンダーが見える位置で切る','後肢から前胸へ1本のライン'),
      ('④','前肢','およそ45度','足を持ち、足先から肘へ広がるように','後肢と太さをそろえる'),
      ('⑤','前胸','境を決める','耳から前肢を結んだところを境にする','反対側も同じ位置から'),
      ('⑥','前胸','いちばん高く','胸の骨のいちばん前をいちばん高くする','アンダーまでつなげる')]
y=430; rh=470
for no,pl,what,how,pt in rows:
    d.rounded_rectangle((120,y,W-120,y+rh-40),40,fill=WHITE)
    d.ellipse((160,y+60,320,y+220),fill=YEL); d.text((240-tw(d,no,F(BK,100))//2,y+70),no,font=F(BK,100),fill=BROWN)
    d.text((170,y+245),pl,font=F(BK,64),fill=BROWN)
    d.text((400,y+50),what,font=F(BK,80),fill=BROWN)
    d.text((400,y+165),how,font=F(MD,50),fill=GREY)
    d.rounded_rectangle((400,y+255,400+tw(d,'POINT  '+pt,F(BD,52))+60,y+345),30,fill=(252,244,214))
    d.text((430,y+265),'POINT  '+pt,font=F(BD,52),fill=BROWN)
    y+=rh
foot(d,'1/2')
p2=Image.new('RGB',(W,H),CREAM); d=ImageDraw.Draw(p2)
head(d,'ポメラニアンのアンダーライン','刈り方シート ②写真で見る')
cw=(W-240-80)//2; ch=int(cw*1.45)
photo(p2,'seg/p1_still.png',120,520,cw,ch,'後ろ：アーチ',YEL,BROWN,0.75)
photo(p2,'seg/p2_still.png',120+cw+80,520,cw,ch,'横：1本のライン',YEL,BROWN,0.75)
y0=520+ch+150; ch2=int(cw*0.8)
photo(p2,'seg/end_0.png',120,y0,cw,ch2,'カット前',BROWN,WHITE,0.42)
photo(p2,'seg/end_1.png',120+cw+80,y0,cw,ch2,'仕上がり',YEL,BROWN,0.42)
y=y0+ch2+70
d.text((140,y),'後肢 → お腹 → 前胸を、1本につなぐ。',font=F(BK,72),fill=BROWN)
foot(d,'2/2')
os.makedirs('gift',exist_ok=True)
p1.save('gift/karikata_underline_v1.pdf',save_all=True,append_images=[p2],resolution=300)
s=Image.new('RGB',(1260,877),'white'); s.paste(p1.resize((620,877)),(0,0)); s.paste(p2.resize((620,877)),(640,0)); s.save('gift/check.jpg',quality=88)
