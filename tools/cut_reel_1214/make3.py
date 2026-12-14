import sys, os, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make as M
from lib1214 import *
from PIL import Image, ImageDraw, ImageFilter
MMC['5mm']=(246,215,122)
DOG='dog/dog_{}.png'
def overlay_title():
    big = Image.new('RGBA', (int(W*S), int(H*S)), (0, 0, 0, 0))
    sh = Image.new('RGBA', big.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); d = ImageDraw.Draw(big)
    ribbon(d, big.width//2, 70, '✂ 全身バリカン', F(BK, 46))
    rows = [(200, [('チワワの', (255,255,255))], F(BK, 56)),
            (285, [('全身', ORANGE), ('バリカン', (255,255,255))], F(BK, 124)),
            (440, [('刃は', (255,255,255)), ('5mm', YEL), ('・毛流に沿って', (255,255,255))], F(BK, 44))]
    for y, parts, f in rows:
        tot = sum(text_w(d,t,f) for t,_ in parts); x=(big.width-tot)//2
        for t,_ in parts: ds.text((x+4,y+6),t,font=f,fill=(0,0,0,170)); x+=text_w(d,t,f)
    big = Image.alpha_composite(big, sh.filter(ImageFilter.GaussianBlur(6))); d = ImageDraw.Draw(big)
    for y, parts, f in rows:
        tot = sum(text_w(d,t,f) for t,_ in parts); x=(big.width-tot)//2
        for t,c in parts: d.text((x,y),t,font=f,fill=c); x+=text_w(d,t,f)
    return big.resize((W,H), Image.LANCZOS)
P='5mm'
def telop(point):
    big=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(big)
    f=F(BK,54); fp=F(BK,34)
    lines=point.split('／')
    tw=max(text_w(d,l,f) for l in lines); bw=min(max(tw+80,420),700); x0=40; y0=1440; bh=96+72*len(lines)
    sh=Image.new('RGBA',big.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((x0,y0+8,x0+bw,y0+bh+8),28,fill=(0,0,0,90))
    big=Image.alpha_composite(big,sh.filter(ImageFilter.GaussianBlur(10))); d=ImageDraw.Draw(big)
    d.rounded_rectangle((x0,y0,x0+bw,y0+bh),28,fill=(35,26,22,235))
    d.rounded_rectangle((x0+28,y0+22,x0+28+150,y0+22+54),27,fill=RED)
    d.text((x0+28+75-text_w(d,'POINT',fp)/2,y0+27),'POINT',font=fp,fill=(255,255,255))
    for i,l in enumerate(lines):
        ff=f
        while text_w(d,l,ff)>bw-60: ff=F(BK,ff.size-2)
        d.text((x0+30,y0+90+72*i),l,font=ff,fill=YEL)
    return big.resize((W,H),Image.LANCZOS)
def overlay_label(ti,sub,pill,card=None,_o=overlay_label):
    base=_o(ti,sub,pill,card)
    pt=TEL.get((ti,sub))
    return Image.alpha_composite(base,telop(pt)) if pt else base
SC = [
 ('title',[('b',6.2,11.6)],1.0,'','','',None,'チワワの全身バリカン。刃は5ミリ。もうりゅうに沿って、場所ごとに刈ります。'),
 ('still','st_body.png',0,'① ボディ','まず毛流を見る：頭から放射状',P,'body','まず、もうりゅうを見ます。頭から、放射状に、け が流れています。'),
 ('clip',[('b',42.0,56.0)],2.0,'① ボディ','矢印の向きに沿って刈る',P,'body','この矢印の向きに沿って、ボディを刈ります。'),
 ('clip',[('b',86.0,102.0)],2.0,'② 脇','前足を上げて、毛流に沿って',P,'armpit','脇は、前足を上げて、もうりゅうに沿って刈ります。'),
 ('still','st_waki.png',0,'③ 脇の筋に注意','足を上げると、筋が出る',P,'armpit','注意。足を上げると、脇に筋が出ます。'),
 ('clip',[('b',114.0,131.0)],2.0,'③ 脇の筋に注意','筋とは逆の方向に、向きを変える',P,'armpit','刃が入らないように、筋とは逆の方向に、向きを変えます。'),
 ('still','st_front.png',0,'④ 前肢','手根球の出っぱりに注意',P,'front','前肢は、足の後ろ側にある、しゅこんきゅうの出っぱりに注意。'),
 ('clip',[('b',135.6,150.8)],2.0,'④ 前肢','手根球に刃を当てない',P,'front','ここに刃を当てないように、刈ります。'),
 ('still','st_hind.png',0,'⑤ 後肢','タックアップに注意',P,'hind','後肢は、胴とのつなぎ目、タックアップに注意。'),
 ('clip',[('b',164.0,181.0)],2.0,'⑤ 後肢','タックアップに刃が入らないように',P,'hind','つなぎ目に、刃が入らないように刈ります。'),
 ('still','st_hock.png',0,'⑥ 飛節','かかとの関節に注意',P,'hock','ひせつは、後ろ足の、かかとの関節です。'),
 ('clip',[('b',200.0,216.0)],2.0,'⑥ 飛節','向きを変えて刈る',P,'hock','刃が入らないように、向きを変えて刈ります。'),
 ('still','st_belly.png',0,'⑦ お腹','真ん中に筋が出やすい',P,'belly','お腹は、真ん中に、筋が出やすいです。'),
 ('clip',[('b',262.0,279.0)],2.0,'⑦ お腹','真ん中の筋は、斜めに刈る',P,'belly','真ん中の筋は、斜めに刈ると良いです。'),
 ('clip',[('a',20.0,34.0)],2.0,'⑧ 首（最後）','後頭部より少し下〜あごのラインを結ぶ',P,'neck','最後に首。後頭部より少し下から、あごのラインを結んだところを刈ります。'),
 ('clip',[('b',296.2,299.6)],1.0,'仕上がり','全身、毛流に沿ってすっきり','',None,'全身バリカン、仕上がりです。'),
 ('end',[],1.0,'','','',None,'次は、足回りに続きます。保存して、次のカットで見返してね。'),
]
TEL={
 ('① ボディ','まず毛流を見る：頭から放射状'):'毛流は、頭から放射状',
 ('① ボディ','矢印の向きに沿って刈る'):'矢印の向きに沿って刈る',
 ('② 脇','前足を上げて、毛流に沿って'):'前足を上げて、脇を出す',
 ('③ 脇の筋に注意','足を上げると、筋が出る'):'足を上げると、脇に筋',
 ('③ 脇の筋に注意','筋とは逆の方向に、向きを変える'):'筋と逆の方向に／向きを変える',
 ('④ 前肢','手根球の出っぱりに注意'):'手根球は、足の後ろ側',
 ('④ 前肢','手根球に刃を当てない'):'手根球に、刃を当てない',
 ('⑤ 後肢','タックアップに注意'):'タックアップ＝／後肢と胴のつなぎ目',
 ('⑤ 後肢','タックアップに刃が入らないように'):'つなぎ目に、刃を入れない',
 ('⑥ 飛節','かかとの関節に注意'):'飛節は、かかとの関節',
 ('⑥ 飛節','向きを変えて刈る'):'向きを変えて刈る',
 ('⑦ お腹','真ん中に筋が出やすい'):'お腹の真ん中に、筋',
 ('⑦ お腹','真ん中の筋は、斜めに刈る'):'真ん中の筋は、斜めに刈る',
 ('⑧ 首（最後）','後頭部より少し下〜あごのラインを結ぶ'):'首は最後に／後頭部の少し下〜あご',
}
def build():
    os.makedirs(f'{OUT}/f', exist_ok=True)
    run(f'ffmpeg -v error -y -ss 6.5 -i {V["b"]} -frames:v 1 {OUT}/f/before.png')
    run(f'ffmpeg -v error -y -ss 1.2 -i {V["a"]} -frames:v 1 {OUT}/f/after.png')
    segs=[]
    for i,(k,rngs,sp,ti,sub,pill,dg,vo) in enumerate(SC):
        seg=f'{OUT}/s{i:02d}.mkv'; wav=f'{OUT}/vo{i:02d}.wav'; dv=M.tts(vo,wav)
        if k=='still':
            dur=dv+0.7
            ov=overlay_label(ti,sub,pill,DOG.format(dg)); ov.save(f'{OUT}/ov{i:02d}.png')
            run(f'ffmpeg -v error -y -loop 1 -framerate 30 -i {rngs} -i {OUT}/ov{i:02d}.png -i {wav} -filter_complex "[0:v]scale={W}:{H},setsar=1[b];[b][1:v]overlay=0:0,format=yuv444p[o];[2:a]apad,atrim=0:{dur}[aa]" -map "[o]" -map "[aa]" -t {dur} -c:v libx264 -qp 0 -preset ultrafast -c:a pcm_s16le -ar 48000 {seg}')
        elif k in ('clip','title'):
            for src,a,b in rngs: M.no_black(src,a,b)
            dur=sum((b-a)/sp for _,a,b in rngs)
            if dur<dv+0.3: raise SystemExit(f'声が長い {i} {dur:.1f} {dv:.1f}')
            ov=overlay_title() if k=='title' else overlay_label(ti,sub,pill,DOG.format(dg) if dg else None); ov.save(f'{OUT}/ov{i:02d}.png')
            ins=''.join(f' -i {V[src]}' for src,_,_ in rngs)
            parts=''.join(f'[{j}:v]trim=start={a}:end={b},setpts=(PTS-STARTPTS)/{sp},fps=30,scale={W}:{H},setsar=1[p{j}];' for j,(src,a,b) in enumerate(rngs))
            n=len(rngs); cat=''.join(f'[p{j}]' for j in range(n))+f'concat=n={n}:v=1:a=0[v];'
            vf=parts+cat+f'[v][{n}:v]overlay=0:0,format=yuv444p[o];[{n+1}:a]apad,atrim=0:{dur}[aa]'
            run(f'ffmpeg -v error -y{ins} -i {OUT}/ov{i:02d}.png -i {wav} -filter_complex "{vf}" -map "[o]" -map "[aa]" -t {dur} -c:v libx264 -qp 0 -preset ultrafast -c:a pcm_s16le -ar 48000 {seg}')
        else:
            dur=max(6.5,dv+1.2); img=M.panel_next(f'{OUT}/f/before.png',f'{OUT}/f/after.png'); img.save(f'{OUT}/st{i:02d}.png')
            run(f'ffmpeg -v error -y -loop 1 -framerate 30 -i {OUT}/st{i:02d}.png -i {wav} -filter_complex "[1:a]apad,atrim=0:{dur}[a]" -map 0:v -map "[a]" -t {dur} -vf format=yuv444p -c:v libx264 -qp 0 -preset ultrafast -c:a pcm_s16le -ar 48000 {seg}')
        segs.append((seg,dur)); print(i,round(dur,1),round(dv,1),flush=True)
    with open(f'{OUT}/list.txt','w') as f:
        for s_,_ in segs: f.write(f"file '{os.path.abspath(s_)}'\n")
    run(f'ffmpeg -v error -y -f concat -safe 0 -i {OUT}/list.txt -c:v libx264 -crf 14 -preset slow -profile:v high -tune film -x264-params keyint=60 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart {OUT}/reel_v3.mp4')
    print('total',round(sum(d for _,d in segs),1))
build()
