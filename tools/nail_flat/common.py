from PIL import Image, ImageDraw, ImageFont
import math, numpy as np
F="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"; FC={}
def f(s):
    if s not in FC: FC[s]=ImageFont.truetype(F,s)
    return FC[s]
BR=(35,26,23); Y=(246,215,122); CR=(247,239,226); R=(224,65,47)
TOE=(227,165,108); TOE_D=(207,140,82); PAD=(74,59,54); NAIL=(250,246,238); NAIL_O=(90,70,60); QUICK=(226,96,72)
PW,PH=1000,1080
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def card():
    im=Image.new("RGBA",(PW,PH),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([0,0,PW-1,PH-1],36,fill=CR+(255,),outline=(201,168,106,255),width=6)
    return im,d
def label(d,cx,y,t,bg=BR,fg=(255,255,255),s=52):
    w=d.textlength(t,font=f(s))+60
    d.rounded_rectangle([cx-w/2,y,cx+w/2,y+s+34],22,fill=bg); d.text((cx,y+(s+34)/2),t,font=f(s),fill=fg,anchor="mm")
def mk(d): d.text((PW-24,PH-20),"模式図",font=f(28),fill=(150,130,110),anchor="rd")
