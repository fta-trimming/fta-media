import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
import dog
BK='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'; BD='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'; MD='/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc'
F=lambda p,s: ImageFont.truetype(p,s,index=0)
W,H=2480,3508
CREAM=(243,237,227); BROWN=(35,26,23); YEL=(246,215,122); ORANGE=(240,140,40)
def tw(d,t,f): return d.textbbox((0,0),t,font=f)[2]
def head(d,title,sub):
    d.rectangle((0,0,W,360),fill=BROWN)
    d.text((140,70),title,font=F(BK,120),fill=(255,255,255))
    d.text((140,230),sub,font=F(BD,60),fill=YEL)
def foot(d,n):
    d.text((140,H-150),'藤原直英｜アタッチメントで９０％作るカット  @naohide_fujiwara   '+n,font=F(MD,44),fill=(120,100,90))
os.makedirs('gift',exist_ok=True); os.makedirs('gift/dog',exist_ok=True)
for k in ['neck','body','armpit','front','hind','hock','belly','all']: dog.draw(f'gift/dog/{k}.png',k,S=900)
def dogim(k,s): return Image.open(f'gift/dog/{k}.png').convert('RGB').resize((s,s),Image.LANCZOS)
# page1
p1=Image.new('RGB',(W,H),CREAM); d=ImageDraw.Draw(p1)
head(d,'チワワの全身バリカン','刈り方シート ①刈る順番と、気をつけるところ')
rows=[('①','首','後頭部より少し下から、あごのラインを結んだところ','neck'),
      ('②','ボディ','頭から放射状の毛流に沿って','body'),
      ('③','脇','前足を上げて、毛流に沿って','armpit'),
      ('④','脇の筋','筋とは逆の方向に、向きを変える','armpit'),
      ('⑤','前肢','手根球などに気をつけて','front'),
      ('⑥','後肢','タックアップに刃が入らないように','hind'),
      ('⑦','飛節','刃が入らないように、向きを変えて','hock'),
      ('⑧','お腹','真ん中に筋が出やすいので、斜めに','belly')]
y=450; rh=330
for no,pl,memo,k in rows:
    d.rounded_rectangle((120,y,W-120,y+rh-30),40,fill=(255,255,255))
    d.text((170,y+85),no,font=F(BK,100),fill=BROWN)
    d.text((360,y+45),pl,font=F(BK,86),fill=BROWN)
    f=F(MD,52); m=memo
    d.text((360,y+175),m,font=f,fill=(110,92,80))
    im=dogim(k,260); p1.paste(im,(W-120-290,y+20))
    y+=rh
d.text((140,y+10),'毛流に沿って刈る。筋が出る所は、刃が入らないように向きを変える。',font=F(BD,46),fill=BROWN)
foot(d,'1/2')
# page2
p2=Image.new('RGB',(W,H),CREAM); d=ImageDraw.Draw(p2)
head(d,'チワワの全身バリカン','刈り方シート ②全体の流れと仕上がり')
d.rounded_rectangle((120,460,W-120,1560),50,fill=(255,255,255))
p2.paste(dogim('all',1000),((W-1000)//2,500))
d.text((200,500),'黄色＝バリカンで刈る所',font=F(BK,60),fill=BROWN)
flow='首 → ボディ → 脇 → 前肢 → 後肢 → 飛節 → お腹'
f=F(BK,66); d.text(((W-tw(d,flow,f))//2,1600),flow,font=f,fill=BROWN)
ims=['out/f/before.png','out/f/after.png']; lbs=['刈る前','仕上がり']
cw=(W-240-80)//2; ch=int(cw*1.05); y0=1820
for i,(im,lb) in enumerate(zip(ims,lbs)):
    m=Image.open(im).convert('RGB'); iw,ih=m.size; r=cw/ch; nh=int(iw/r); top=int((ih-nh)*0.5)
    m=m.crop((0,top,iw,top+nh)).resize((cw,ch),Image.LANCZOS)
    x=120+i*(cw+80); mask=Image.new('L',(cw,ch),0); ImageDraw.Draw(mask).rounded_rectangle((0,0,cw,ch),40,fill=255); p2.paste(m,(x,y0),mask)
    f=F(BK,56); w=tw(d,lb,f)+70; d.rounded_rectangle((x+(cw-w)//2,y0-50,x+(cw+w)//2,y0+40),30,fill=BROWN if i==0 else ORANGE); d.text((x+(cw-w)//2+35,y0-45),lb,font=f,fill=(255,255,255))
y=y0+ch+60
d.rounded_rectangle((120,y,W-120,y+230),40,fill=BROWN)
d.rounded_rectangle((180,y+40,400,y+120),24,fill=YEL); d.text((215,y+42),'次回',font=F(BK,56),fill=BROWN)
d.text((440,y+30),'チワワの足回り',font=F(BK,96),fill=(255,255,255))
d.text((180,y+140),'次の回で、足回りを紹介します',font=F(MD,50),fill=YEL)
foot(d,'2/2')
p1.save('gift/karikata_zenshin_v1.pdf',save_all=True,append_images=[p2],resolution=300)
s=Image.new('RGB',(1260,877),'white'); s.paste(p1.resize((620,877)),(0,0)); s.paste(p2.resize((620,877)),(640,0)); s.save('gift/check.jpg',quality=88)
