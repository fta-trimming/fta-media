import sys; sys.path.insert(0,'.')
from ann import *
from PIL import Image
k=1.5; D=(0.137,0.102,0.09)
sf,c=surf('fr/b6.5.png'); ox,oy=90*k,470*k
for tx,ty in [(560,380),(600,520),(520,700),(330,760),(140,860),(600,780)]:
    arrow(c,ox+30*k,oy,tx*k,ty*k)
ring(c,ox,oy,40*k,col=YEL)
tag(c,ox+150*k,oy-120*k,'頭から放射状',bg=D,fg=YEL)
save(sf,'st_body.png')
sf,c=surf('fr/b120.png')
dashed(c,[(340*k,500*k),(400*k,480*k),(470*k,470*k)]); tag(c,300*k,400*k,'脇の筋')
arrow(c,520*k,620*k,380*k,560*k); tag(c,560*k,700*k,'向きを変える',bg=D,fg=YEL)
save(sf,'st_waki.png')
sf,c=surf('fr/b141.png'); ring(c,300*k,720*k,55*k); tag(c,300*k,600*k,'手根球'); save(sf,'st_front.png')
sf,c=surf('fr/b170.png'); ring(c,470*k,405*k,60*k); tag(c,470*k,280*k,'タックアップ'); save(sf,'st_hind.png')
sf,c=surf('fr/b268.png'); dashed(c,[(300*k,60*k),(300*k,440*k)]); tag(c,470*k,200*k,'真ん中の筋')
arrow(c,180*k,360*k,330*k,250*k); arrow(c,170*k,180*k,320*k,90*k); tag(c,180*k,470*k,'斜めに刈る',bg=D,fg=YEL)
save(sf,'st_belly.png')
o=Image.new('RGB',(360*5,640))
for i,n in enumerate(['body','waki','front','hind','belly']): o.paste(Image.open(f'st_{n}.png').resize((360,640)),(360*i,0))
o.save('/tmp/st.jpg')
