from PIL import Image, ImageDraw, ImageFont
BK='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'; BD='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'; MD='/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc'
F=lambda p,s: ImageFont.truetype(p,s,index=0)
W,H=2480,3508
CREAM=(243,237,227); BROWN=(35,26,23); YEL=(246,215,122)
MMC={'2mm':(239,79,134),'6mm':(75,63,240),'13mm':(243,154,30),'25mm':(41,182,246),'ハサミ':(246,200,60)}
def tw(d,t,f): return d.textbbox((0,0),t,font=f)[2]
def head(d,title,sub):
    d.rectangle((0,0,W,360),fill=BROWN)
    d.text((140,70),title,font=F(BK,120),fill=(255,255,255))
    d.text((140,230),sub,font=F(BD,60),fill=YEL)
def foot(d,n):
    t='藤原直英｜アタッチメントで９０％作るカット  @naohide_fujiwara   '+n
    d.text((140,H-150),t,font=F(MD,44),fill=(120,100,90))
# page1
p1=Image.new('RGB',(W,H),CREAM); d=ImageDraw.Draw(p1)
head(d,'トイプードルのマッシュ','刈り方シート ①アタッチメント（場所ごとのミリ数）')
rows=[('①','ストップ周り','2mm','目頭のあたりをすっきり'),('②','リップ','2mm','口のまわりを短く'),('③','頭頂部','25mm','マッシュの、大きめの頂点'),('④','フェイクイヤーの境','13mm','首との境目を、上から下へ'),('⑤','あご下','6mm','マッシュのあご下'),('⑥','マズル・あご下サイド','13mm','輪郭を作る'),('⑦','マズルサイド','13mm','横から見た丸み'),('⑧','目の上','6mm','目にかからない長さに')]
y=480
for no,pl,mm,memo in rows:
    d.rounded_rectangle((120,y,W-120,y+300),40,fill=(255,255,255))
    d.text((180,y+90),no,font=F(BK,100),fill=BROWN)
    d.text((380,y+60),pl,font=F(BK,84),fill=BROWN)
    d.text((380,y+185),memo,font=F(MD,54),fill=(110,92,80))
    c=MMC[mm]; pw=tw(d,mm,F(BK,90))+170; px=W-160-pw
    d.rounded_rectangle((px,y+80,px+pw,y+220),70,fill=c)
    d.text((px+85,y+92),mm,font=F(BK,90),fill=(255,255,255))
    y+=340
d.text((140,y+20),'場所ごとにミリ数を先に決めて刈ると、ハサミは出ている毛をそろえるだけ。',font=F(BD,54),fill=BROWN)
foot(d,'1/2')
# page2
p2=Image.new('RGB',(W,H),CREAM); d=ImageDraw.Draw(p2)
head(d,'トイプードルのマッシュ','刈り方シート ②ハサミで仕上げ')
steps=[('⑨','目にかかる毛をカット','シザーリング'),('⑩','マズル','パックリ割れるので、真ん中から分けてコーミング'),('⑪','あご下から切り上げ','幅は、目じりが目安'),('⑫','バランスを調整','最後に全体を見て')]
y=470
for no,t,m in steps:
    d.rounded_rectangle((120,y,W-120,y+250),40,fill=(255,255,255))
    d.text((180,y+70),no,font=F(BK,96),fill=BROWN)
    d.text((380,y+40),t,font=F(BK,80),fill=BROWN); d.text((380,y+150),m,font=F(MD,52),fill=(110,92,80))
    y+=285
ims=['out/f/before.png','out/f/attach.png','out/f/after.png']; lbs=['刈る前','アタッチメント後','仕上げ']
cw=(W-240-2*60)//3; ch=int(cw*1.7); y0=y+120
for i,(im,lb) in enumerate(zip(ims,lbs)):
    m=Image.open(im).convert('RGB'); iw,ih=m.size; r=cw/ch; nh=int(iw/r); top=int((ih-nh)*0.3)
    m=m.crop((0,top,iw,top+nh)).resize((cw,ch),Image.LANCZOS)
    x=120+i*(cw+60); mask=Image.new('L',(cw,ch),0); ImageDraw.Draw(mask).rounded_rectangle((0,0,cw,ch),40,fill=255); p2.paste(m,(x,y0),mask)
    f=F(BK,56); w=tw(d,lb,f)+70; d.rounded_rectangle((x+(cw-w)//2,y0-50,x+(cw+w)//2,y0+40),30,fill=BROWN if i<2 else (240,140,40)); d.text((x+(cw-w)//2+35,y0-45),lb,font=f,fill=(255,255,255))
foot(d,'2/2')
p1.save('gift/karikata_mash_v3.pdf',save_all=True,append_images=[p2],resolution=300)
p1.resize((620,877)).save('gift/p1.jpg'); p2.resize((620,877)).save('gift/p2.jpg')
