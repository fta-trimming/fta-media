# 注釈を描いた止め画（720x1280 の元のコマに、1080 の大きさで描いて縮める）
import cairocffi as cairo, math
from PIL import Image
YEL=(0.965,0.843,0.478); RED=(0.88,0.2,0.2); WH=(1,1,1); BR=(0.137,0.102,0.09)
def surf(png):
    im=Image.open(png).convert('RGB').resize((1080,1920),Image.LANCZOS); im.save('/tmp/_a.png')
    sf=cairo.ImageSurface.create_from_png('/tmp/_a.png'); c=cairo.Context(sf); return sf,c
def arrow(c,x1,y1,x2,y2,col=YEL,w=14,head=34,curve=None):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw,cc in ((w+10,BR),(w,col)):
        c.set_source_rgb(*cc); c.set_line_width(lw); c.move_to(x1,y1)
        if curve: c.curve_to(*curve,x2,y2)
        else: c.line_to(x2,y2)
        c.stroke()
    a=math.atan2(y2-y1,x2-x1) if not curve else math.atan2(y2-curve[3],x2-curve[2])
    pts=[(x2+math.cos(a)*head*0.3,y2+math.sin(a)*head*0.3),(x2-math.cos(a-0.5)*head,y2-math.sin(a-0.5)*head),(x2-math.cos(a+0.5)*head,y2-math.sin(a+0.5)*head)]
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path()
    c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*BR); c.set_line_width(4); c.stroke()
def dashed(c,pts,col=RED,w=12):
    c.set_dash([26,18]); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw,cc in ((w+8,WH),(w,col)):
        c.set_source_rgb(*cc); c.set_line_width(lw); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.stroke()
    c.set_dash([])
def ring(c,x,y,r,col=RED,w=12):
    for lw,cc in ((w+8,WH),(w,col)):
        c.set_source_rgb(*cc); c.set_line_width(lw); c.arc(x,y,r,0,2*math.pi); c.stroke()
def tag(c,x,y,text,bg=RED,fg=WH,size=46):
    c.select_font_face('Noto Sans CJK JP',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    xb,_,_,_,xa,_=c.text_extents(text); pw=xa+50; ph=size+34
    c.new_sub_path(); r=22; x0=x-pw/2; y0=y-ph/2
    c.arc(x0+pw-r,y0+r,r,-math.pi/2,0); c.arc(x0+pw-r,y0+ph-r,r,0,math.pi/2); c.arc(x0+r,y0+ph-r,r,math.pi/2,math.pi); c.arc(x0+r,y0+r,r,math.pi,1.5*math.pi); c.close_path()
    c.set_source_rgb(*bg); c.fill_preserve(); c.set_source_rgb(*WH); c.set_line_width(4); c.stroke()
    c.set_source_rgb(*fg); c.move_to(x-xa/2-xb, y+size*0.36); c.show_text(text)
def save(sf,out):
    sf.write_to_png('/tmp/_b.png'); Image.open('/tmp/_b.png').convert('RGB').resize((720,1280),Image.LANCZOS).save(out)
