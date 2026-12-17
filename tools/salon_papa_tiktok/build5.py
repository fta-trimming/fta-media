import subprocess, os, json, math, sys, wave
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H=720,1280; S=2
FB='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
SID=10
def say(t,path):
    with wave.open(path) as f: return f.getnframes()/f.getframerate()
def txt(lines,path,y,sub,accent,acol):
    size=60 if max(len(x) for x in lines)<9 else 54
    im=Image.new('RGBA',(W*S,H*S),(0,0,0,0)); f=ImageFont.truetype(FB,size*S,index=0)
    sh=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(im); ds=ImageDraw.Draw(sh)
    lh=int(size*S*1.3); tot=lh*len(lines); y0=int(H*S*y-tot/2)
    for i,l in enumerate(lines):
        w=d.textlength(l,font=f); x=(W*S-w)/2; yy=y0+i*lh
        ds.text((x,yy),l,font=f,fill=(0,0,0,180),stroke_width=int(11*S),stroke_fill=(0,0,0,180))
        d.text((x,yy),l,font=f,fill=(acol if accent==i else (255,255,255,255)),stroke_width=int(4*S),stroke_fill=(60,30,30,255))
    if sub:
        f2=ImageFont.truetype(FB,int(size*0.46)*S,index=0)
        for j,l in enumerate(sub):
            w=d.textlength(l,font=f2); x=(W*S-w)/2; yy=y0+tot+int(26*S)+j*int(size*0.46*S*1.45)
            ds.text((x,yy),l,font=f2,fill=(0,0,0,180),stroke_width=int(8*S),stroke_fill=(0,0,0,180))
            d.text((x,yy),l,font=f2,fill='white',stroke_width=int(2*S),stroke_fill=(60,30,30,255))
    sh=sh.filter(ImageFilter.GaussianBlur(6*S)); Image.alpha_composite(sh,im).resize((W,H),Image.LANCZOS).save(path)
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
END=(['PAPA de GIGI'],['盛岡市菜園のドッグケアサロン','ご予約はすべてLINEから（プロフィールへ）'],'もりおかし、さいえんの、ぱぱでじじ。ご予約は、プロフィールのラインから！')
def VF(src):
    w,h=map(int,subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0',f'src/{src}.mp4'],capture_output=True,text=True).stdout.strip().split(','))
    if w>h: return "[0:v]fps=30,split[a][b];[a]scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,boxblur=30:3,eq=brightness=-0.22:saturation=0.35[bg];[b]scale=720:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,format=yuv444p,setsar=1[v]"
    return "[0:v]fps=30,pad=720:1280:(720-iw)/2:(1280-ih)/2:color=0x2b2233,format=yuv444p,setsar=1[v]"
CRF='16'
def build(name,scenes,music,bpm,acol):
    B=60/bpm; wd=f'seg5/{name}'; os.makedirs(wd,exist_ok=True); lst=[]; T=0; starts=[]
    for i,sc in enumerate(scenes):
        src,ss,lines,sub,y,acc,voice=sc
        vd=say(voice,f'{wd}/w{i}.wav')
        beats=math.ceil((vd+0.22)/B/2)*2; du=round(beats*B,4)
        L=dur(f'src/{src}.mp4'); ss=max(0,min(ss,L-du-0.05))
        o=f'{wd}/t{i}.png'; txt(lines,o,y,sub,acc,acol)
        s=f'{wd}/q{i}.mkv'; starts.append(T); T+=du
        if i>0 and os.path.exists(s): lst.append(f"file 'q{i}.mkv'"); continue
        if i==0:
            D=int(round((0.5-y)*H)); yexp=f"'if(lt(t,0.9),{D},if(lt(t,1.35),{D}*(1-(1-pow(1-(t-0.9)/0.45,3))),0))'"
        else:
            yexp="'if(lt(t,0.12),(0.12-t)/0.12*60,0)'"
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(du),'-i',f'src/{src}.mp4','-loop','1','-t',str(du),'-i',o,
          '-filter_complex',VF(src)+f";[1:v]format=rgba[t];[v][t]overlay=x=0:y={yexp}:format=auto:shortest=1,format=yuv444p",
          '-an','-c:v','libx264','-qp','0','-preset','ultrafast',s],check=True)
        lst.append(f"file 'q{i}.mkv'")
    open(f'{wd}/list.txt','w').write('\n'.join(lst))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{wd}/list.txt','-c','copy',f'{wd}/vid.mkv'],check=True)
    inp=[]; fl=[]
    for i,st in enumerate(starts):
        inp+=['-i',f'{wd}/w{i}.wav']; ms=int((st+0.06)*1000); fl.append(f'[{i+1}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[a{i}]')
    k=len(starts)+1
    filt=';'.join(fl)+';'+''.join(f'[a{i}]' for i in range(len(starts)))+f'amix=inputs={len(starts)}:normalize=0,volume=1.6[vo];[{k}:a]atrim=0:{T},volume=0.32,afade=t=out:st={T-1.0}:d=1.0[m0];[vo]asplit=2[vo1][sc];[m0][sc]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=250[md];[vo1][md]amix=inputs=2:normalize=0,alimiter=limit=0.95[aout]'
    os.makedirs('out15',exist_ok=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{wd}/vid.mkv']+inp+['-i',music,'-filter_complex',filt,'-map','0:v','-map','[aout]','-t',str(T),
      '-c:v','libx264','-crf',CRF,'-preset','slow','-profile:v','high','-tune','film','-pix_fmt','yuv420p','-g','60','-c:a','aac','-b:a','192k','-movflags','+faststart',f'out15/{name}.mp4'],check=True)
    return round(T,2)
YEL=(255,236,120,255); PINK=(255,182,206,255); MINT=(160,240,214,255)
END=(['PAPA de GIGI'],['盛岡市菜園のドッグケアサロン','ご予約はすべてLINEから（プロフィールへ）'],'もりおかし、さいえんの、ぱぱでじじ。ご予約は、プロフィールのラインからどうぞ。')
K='bgm/kasumisou.mp3'; A='bgm/ashiato.mp3'; N='bgm/nonbiri.mp3'
V={}
V['v1']=dict(m=K,c=PINK,s=[
 ('i1908',1.0,['盛岡市のドッグサロン','かゆみ・赤み','相談できます'],None,0.16,0,'もりおかしの、ドッグサロン。かゆみや赤み、相談できます。'),
 ('d5_6',3.0,['手でこすらず','マイクロバブルで'],None,0.16,1,'ぱぱでじじは、手で強くこすらず、マイクロバブルで洗います。'),
 ('e18_10',12.0,['泡で包んで','やさしく'],None,0.16,1,'たっぷりの泡で、包むように。'),
 ('e18_6',22.0,['皮膚と毛を見て','ケアをご提案'],None,0.16,1,'皮膚と毛の状態を見て、その子に合うケアをご提案します。'),
 ('c29_2',3.0,['スタッフが','ていねいに'],None,0.16,1,'スタッフが、一頭一頭ていねいにお預かりします。'),
 ('c29_5',1.0,END[0],END[1],0.12,None,END[2])])
V['v2']=dict(m=A,c=MINT,s=[
 ('i1908',1.0,['盛岡市のドッグサロン','どんなお店？'],None,0.16,0,'もりおかしの、ドッグサロン。どんなお店か、ご紹介します。'),
 ('i1908',16.0,['お肌と毛のケアを','大切にしています'],None,0.16,1,'菜園にある、お肌と毛のケアを大切にするお店です。'),
 ('c29_2',8.0,['明るい店内で','一頭ずつ'],None,0.16,1,'明るい店内で、一頭ずつ、ていねいにお預かり。'),
 ('a1016',3.0,['こすらない','泡のシャンプー'],None,0.16,0,'シャンプーは、こすらない泡のシャンプー。'),
 ('d5_1',0.5,['フード・ケア用品も','そろっています'],None,0.82,0,'フードやケア用品も、お店で選べます。'),
 ('c29_6',2.0,END[0],END[1],0.12,None,END[2])])
V['v3']=dict(m=N,c=YEL,s=[
 ('i1876',0.5,['盛岡市のドッグサロン','こすらない','シャンプー'],None,0.16,0,'もりおかしの、ドッグサロン。こすらないシャンプーの、こだわりです。'),
 ('c29_7',17.0,['① 泡のお風呂で','包みこむ'],None,0.16,0,'その1。泡のお風呂で、包みこみます。'),
 ('d5_6',8.0,['② マイクロバブルで','やさしく流す'],None,0.16,0,'その2。マイクロバブルで、やさしく流します。'),
 ('e18_6',30.0,['③ 皮膚を見ながら','乾かす'],None,0.16,0,'その3。皮膚の状態を見ながら、乾かします。'),
 ('c29_6',20.0,['洗うときの刺激を','へらしたい子に'],None,0.14,1,'洗うときの刺激を減らしたい子に、おすすめです。'),
 ('c29_5',8.0,END[0],END[1],0.12,None,END[2])])
V['v4']=dict(m=K,c=MINT,s=[
 ('i1908',1.0,['盛岡市のドッグサロン','への来かた'],None,0.16,0,'もりおかしの、ドッグサロン、ぱぱでじじへの来かたです。'),
 ('r1',10.5,['大沢川原駐車場に','入ります'],None,0.2,0,'車は、大沢川原駐車場へ。'),
 ('r4_walk',1.5,['お店の駐車場は','2台分'],None,0.2,1,'駐車場の中に、お店の分が2台あります。'),
 ('r4_walk',21.5,['北側の通り口から','歩いてすぐ'],None,0.2,0,'北側の通り口から、歩いてすぐです。'),
 ('i1908',9.0,['この看板が','目印です'],None,0.16,1,'盛岡城跡公園の石垣の向かい。この看板が目印です。'),
 ('i1908',16.0,['10時〜19時','水曜・不定休'],None,0.16,0,'営業は10時から19時。お休みは水曜日と、不定休です。'),
 ('c29_5',3.0,END[0],END[1],0.12,None,END[2])])
V['v5']=dict(m=A,c=YEL,s=[
 ('p14',1.0,['盛岡市のドッグサロン','ふだんの様子'],None,0.22,0,'もりおかしの、ドッグサロン。ふだんの様子です。'),
 ('p14',7.0,['目線を合わせて','ゆっくり'],None,0.22,0,'目線を合わせて、ゆっくりふれあいます。'),
 ('p13',9.5,['だっこは','ひざの上で'],None,0.22,1,'だっこは、ひざの上でやさしく。'),
 ('c29_2',12.0,['みんなで','ていねいに'],None,0.16,1,'スタッフみんなで、ていねいにお預かりします。'),
 ('p13',19.5,['はじめての子も','ご相談ください'],None,0.22,0,'はじめての子も、お気軽にご相談ください。'),
 ('p14',13.0,END[0],END[1],0.12,None,END[2])])
V['v6']=dict(m=N,c=PINK,s=[
 ('e18_6',5.0,['盛岡市のドッグサロン','肌が弱い子へ'],None,0.16,0,'もりおかしの、ドッグサロン。肌が弱い子の、飼い主さんへ。'),
 ('e18_10',20.0,['こすらない','泡のシャンプー'],None,0.16,0,'ぱぱでじじは、こすらない、泡のシャンプー。'),
 ('d5_6',14.0,['マイクロバブルで','やさしく流す'],None,0.16,0,'マイクロバブルで、やさしく流します。'),
 ('e18_6',40.0,['皮膚と毛を見て','合うケアを'],None,0.16,1,'皮膚と毛の状態を見て、その子に合うケアをご提案。'),
 ('d5_1',3.0,['おうちケアの','ご相談も'],None,0.82,0,'お店には、ケア用品もあります。おうちでのケアも、ご相談ください。'),
 ('c29_6',28.0,END[0],END[1],0.12,None,END[2])])
V['v7']=dict(m=K,c=YEL,s=[
 ('i1876',8.0,['盛岡市のドッグサロン','シャンプーの流れ'],None,0.16,0,'もりおかしの、ドッグサロン。シャンプーの流れをご紹介します。'),
 ('p19',8.5,['① シャワーで','しっかりぬらす'],None,0.2,0,'まずは、シャワーでしっかりぬらします。'),
 ('p18',8.5,['② 泡で','こすらず洗う'],None,0.2,0,'次に、泡でこすらずに洗います。'),
 ('p17',8.5,['③ 泡のお風呂で','すみずみまで'],None,0.18,0,'泡のお風呂で、すみずみまで。'),
 ('p16',5.5,['④ ブラシで','ていねいに乾かす'],None,0.2,0,'最後に、ブラシでていねいに乾かします。'),
 ('e18_15',13.0,END[0],END[1],0.12,None,END[2])])
V['v8']=dict(m=A,c=MINT,s=[
 ('i1908',1.0,['盛岡市のドッグサロン','はじめての方へ'],None,0.16,0,'もりおかしの、ドッグサロン。はじめての方へ。'),
 ('a1016',17.0,['① こすらない','泡のシャンプー'],None,0.16,0,'その1。こすらない、泡のシャンプー。'),
 ('e18_6',25.0,['② その子に合う','ケアをご提案'],None,0.16,0,'その2。その子に合うケアを、ご提案します。'),
 ('r4_walk',1.5,['③ 駐車場','2台分あります'],None,0.2,0,'その3。駐車場も、2台分あります。'),
 ('i1908',16.0,['10時〜19時','水曜・不定休'],None,0.16,0,'営業は10時から19時。お休みは水曜日と、不定休です。'),
 ('c29_5',1.0,['ご予約は','すべてLINEから'],['プロフィールのLINEからどうぞ'],0.12,1,'ご予約は、すべてラインから。プロフィールから、どうぞ。')])
V['v9']=dict(m=N,c=PINK,s=[
 ('c29_2',1.0,['盛岡市のドッグサロン','一頭一頭','ていねいに'],None,0.16,0,'もりおかしの、ドッグサロン。一頭一頭、ていねいに。'),
 ('i1876',2.0,['シャンプーも','スタッフの手で'],None,0.16,0,'シャンプーも、スタッフがていねいに。'),
 ('d5_7',2.0,['お顔まわりは','正面から見て'],None,0.16,0,'お顔まわりは、正面から見て整えます。'),
 ('e18_6',50.0,['皮膚と毛の状態を','見ながら'],None,0.16,0,'皮膚と毛の状態を、見ながらケアします。'),
 ('p14',3.0,['気になることは','ご相談ください'],None,0.22,0,'気になることは、何でもご相談ください。'),
 ('c29_6',8.0,END[0],END[1],0.12,None,END[2])])
res={}
if sys.argv[1].startswith('crf='): CRF=sys.argv[1][4:]; sys.argv.pop(1)
for k in sys.argv[1:]:
    v=V[k]; res[k]=build(k,v['s'],'bgm/silence.mp3',120,v['c']); print(k,res[k],flush=True)
