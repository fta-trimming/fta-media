import os
from PIL import Image, ImageDraw, ImageFont
BK='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'; BD='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'; MD='/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc'
F=lambda p,s: ImageFont.truetype(p,s,index=0)
W,H=2480,3508
CREAM=(243,237,227); BROWN=(35,26,23); YEL=(246,215,122); ORANGE=(240,140,40); WHITE=(255,255,255)
def tw(d,t,f): return d.textbbox((0,0),t,font=f)[2]
def head(d,title,sub):
    d.rectangle((0,0,W,360),fill=BROWN)
    d.text((140,70),title,font=F(BK,116),fill=WHITE)
    d.text((140,230),sub,font=F(BD,58),fill=YEL)
def foot(d,n):
    d.text((140,H-150),'藤原直英｜アタッチメントで９０％作るカット  @naohide_fujiwara   '+n,font=F(MD,44),fill=(120,100,90))
def photo(p, im, x, y, cw, ch, lab, col, tc):
    m=Image.open(im).convert('RGB'); iw,ih=m.size; r=cw/ch
    if iw/ih>r: nw=int(ih*r); m=m.crop(((iw-nw)//2,0,(iw-nw)//2+nw,ih))
    else: nh=int(iw/r); top=int((ih-nh)*0.5); m=m.crop((0,top,iw,top+nh))
    m=m.resize((cw,ch),Image.LANCZOS); mask=Image.new('L',(cw,ch),0); ImageDraw.Draw(mask).rounded_rectangle((0,0,cw,ch),40,fill=255); p.paste(m,(x,y),mask)
    d=ImageDraw.Draw(p); f=F(BK,56); w=tw(d,lab,f)+70
    d.rounded_rectangle((x+(cw-w)//2,y-50,x+(cw+w)//2,y+40),30,fill=col); d.text((x+(cw-w)//2+35,y-45),lab,font=f,fill=tc)
# page1：工程ごとの道具のちがい
p1=Image.new('RGB',(W,H),CREAM); d=ImageDraw.Draw(p1)
head(d,'チワワの足回り','刈り方シート ①バリカン主体 と ハサミだけ のちがい')
cx=[1080,1790]
d.rounded_rectangle((900,430,1430,540),40,fill=YEL); t='バリカン主体'; f=F(BK,60); d.text((1165-tw(d,t,f)//2,445),t,font=f,fill=BROWN)
d.rounded_rectangle((1530,430,2360,540),40,fill=BROWN); t='ハサミだけ'; d.text((1945-tw(d,t,f)//2,445),t,font=f,fill=WHITE)
rows=[('①','足裏','ミニバリカン','肉球からはみ出た毛','ハサミ','肉球からはみ出た毛'),
      ('②','足のフチ','ミニバリカン','フチを刈るだけ','ハサミ','丸く切り回す'),
      ('③','甲','3mmのバリカン','刃の長さで、そろう','セニング','段差をなじませる')]
y=600; rh=520
for no,pl,lt,lm,rt,rm in rows:
    d.rounded_rectangle((120,y,W-120,y+rh-40),40,fill=WHITE)
    d.text((170,y+150),no,font=F(BK,110),fill=BROWN)
    d.text((330,y+165),pl,font=F(BK,88),fill=BROWN)
    d.rounded_rectangle((880,y+40,1450,y+rh-80),30,fill=(252,244,214))
    d.text((920,y+110),lt,font=F(BK,72),fill=BROWN); d.text((920,y+240),lm,font=F(MD,50),fill=(110,92,80))
    d.rounded_rectangle((1510,y+40,W-160,y+rh-80),30,fill=(240,233,222))
    d.text((1550,y+110),rt,font=F(BK,72),fill=BROWN); d.text((1550,y+240),rm,font=F(MD,50),fill=(110,92,80))
    y+=rh
d.rounded_rectangle((120,y+20,W-120,y+560),50,fill=BROWN)
d.rounded_rectangle((180,y+70,480,y+150),30,fill=(214,52,52)); d.text((215,y+72),'POINT',font=F(BK,60),fill=WHITE)
d.text((180,y+190),'ハサミが苦手なら、バリカン主体でOK',font=F(BK,84),fill=YEL)
d.text((180,y+320),'長さは3mmの刃が決めてくれるので、',font=F(BD,58),fill=WHITE)
d.text((180,y+410),'再現性（だれがやっても同じ仕上がり）が高い。',font=F(BD,58),fill=WHITE)
foot(d,'1/2')
# page2：写真で見る
p2=Image.new('RGB',(W,H),CREAM); d=ImageDraw.Draw(p2)
head(d,'チワワの足回り','刈り方シート ②写真で見る（足裏・仕上がり）')
cw=(W-240-80)//2; ch=int(cw*1.0)
photo(p2,'out/g_padL.png',120,520,cw,ch,'足裏：ミニバリカン',YEL,BROWN)
photo(p2,'out/g_padR.png',120+cw+80,520,cw,ch,'足裏：ハサミ',BROWN,WHITE)
ch2=int(cw*1.1); y0=520+ch+140
photo(p2,'out/g_bL.png',120,y0,cw,ch2,'仕上がり：バリカン主体',YEL,BROWN)
photo(p2,'out/g_bR.png',120+cw+80,y0,cw,ch2,'仕上がり：ハサミだけ',BROWN,WHITE)
y=y0+ch2+60
d.text((140,y),'仕上がりは、ほとんど同じ。',font=F(BK,80),fill=BROWN)
d.text((140,y+120),'ハサミに自信がないうちは、バリカン主体で、',font=F(BD,56),fill=(110,92,80))
d.text((140,y+200),'まず「同じ仕上がり」を安定して出せるようにする。',font=F(BD,56),fill=(110,92,80))
foot(d,'2/2')
os.makedirs('gift',exist_ok=True)
p1.save('gift/karikata_ashimawari_v1.pdf',save_all=True,append_images=[p2],resolution=300)
s=Image.new('RGB',(1260,877),'white'); s.paste(p1.resize((620,877)),(0,0)); s.paste(p2.resize((620,877)),(640,0)); s.save('gift/check.jpg',quality=88)
