import sys; sys.path.insert(0,'.')
from ann import *
from PIL import Image
k=1.5; D=(0.137,0.102,0.09)
# 前肢：手根球は足の後ろ側（頭が左＝右が後ろ）
sf,c=surf('fr/b141.png')
ring(c,392*k,655*k,30*k)
arrow(c,520*k,560*k,415*k,632*k,col=WH,w=10,head=28)
tag(c,560*k,525*k,'手根球（後ろ側）')
save(sf,'st_front.png')
# 後肢：タックアップ＝後肢と胴のつなぎ目
sf,c=surf('fr/b170.png')
ring(c,398*k,378*k,34*k)
arrow(c,520*k,520*k,420*k,405*k,col=WH,w=10,head=28)
tag(c,540*k,560*k,'タックアップ')
tag(c,540*k,640*k,'後肢と胴のつなぎ目',bg=D,fg=YEL,size=38)
save(sf,'st_hind.png')
# 飛節：後ろから見たかかとの関節
sf,c=surf('fr/b208.png')
ring(c,575*k,578*k,30*k); ring(c,345*k,618*k,30*k)
tag(c,470*k,470*k,'飛節（かかと）')
save(sf,'st_hock.png')
o=Image.new('RGB',(360*3,640))
for i,n in enumerate(['front','hind','hock']): o.paste(Image.open(f'st_{n}.png').resize((360,640)),(360*i,0))
o.save('/tmp/st3.jpg')
