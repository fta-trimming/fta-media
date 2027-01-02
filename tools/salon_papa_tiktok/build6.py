# PAPA de GIGI TikTok 2周目（2027/1/7〜1/31）。build5.py の続き。文字の見た目は1周目と同じ「ふち文字」だけ（1/2 13:26 藤原さん「タイトルの雰囲気はかえないで」）。card・band は使わない。
import subprocess, os, json, math, sys, wave
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
W,H=720,1280; S=2
FB='/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc'
YEL=(255,236,120,255); PINK=(255,182,206,255); MINT=(160,240,214,255); W1=(255,255,255,255)
E0=['ご予約は LINE・お電話で','プロフィールのURLをコピー／019-656-0567']
E1='もりおかし、さいえんの、ぱぱでじじ。ご予約は、ラインかお電話で。'
E2='ご予約は、ラインかお電話でどうぞ。さいえんの、ぱぱでじじで、お待ちしています。'
E3='気になったら、ラインかお電話で。もりおかし、さいえんの、ぱぱでじじです。'
def end(src,ss,v,y=.12): return (src,ss,['PAPA de GIGI'],E0,y,None,v)
T0='盛岡市のドッグサロン'
M='もりおかしの、ドッグサロン。'
V={
'2027-01-07':dict(look='line',c=MINT,s=[
 ('p6',12,[T0,'冬の乾燥が','気になる子へ'],None,.16,0,M+'冬の乾燥が、気になる子へ。'),
 ('p24',6,['まず 皮膚と毛の','状態を見ます'],None,.16,0,'まず、皮膚と毛の状態を見ます。'),
 ('p10',24,['泡をのせて','強くこすらない'],None,.13,1,'泡をのせて、手で強くこすらずに洗います。'),
 ('phhand',0,['おうち用の','保湿スプレーも'],None,.84,1,'おうちで使える、保湿のスプレーもあります。'),
 ('p4',10.5,['その子に合う','お手入れをご相談'],None,.13,1,'その子に合うお手入れを、いっしょに考えます。'),
 end('p28',1,E1)]),
'2027-01-10':dict(look='line',c=YEL,s=[
 ('i1908',.6,[T0,'お店の中を','歩いてみます'],None,.16,0,M+'お店の中を、歩いてみます。'),
 ('i1908',19.5,['木のわくの','ガラスのドア'],None,.84,1,'木のわくの、ガラスのドアが入口です。'),
 ('shelf',.5,['フードと','ケア用品の棚'],None,.84,1,'中には、フードとケア用品の棚。'),
 ('i1876',5.5,['白いバスタブの','シャンプー台'],None,.84,0,'シャンプー台は、白いバスタブです。'),
 ('c2',14.5,['窓の光が入る','トリミング台'],None,.84,0,'トリミング台には、窓の光が入ります。'),
 end('c5',3,E2)]),
'2027-01-11':dict(look='line',c=PINK,s=[
 ('p5',.3,[T0,'乾かす時間も','ていねいに'],None,.16,0,M+'乾かす時間も、ていねいに。'),
 ('c4',0,['タオルで','水分をふきとる'],None,.13,0,'まずはタオルで、水分をふきとります。'),
 ('p6',6,['毛の根元に','風をあてる'],None,.13,0,'次に、毛の根元へ風をあてます。'),
 ('p16',11.5,['足もとまで','ブラシで'],None,.13,0,'足もとまで、ブラシを入れながら。'),
 ('p4',4,['ふんわり','かるい毛に'],None,.84,0,'ふんわりと、かるい毛になりました。'),
 end('p2',1,E3)]),
'2027-01-14':dict(look='line',c=YEL,s=[
 ('c7',.2,[T0,'泡のお風呂','のぞいてみます'],None,.16,0,M+'泡のお風呂を、のぞいてみます。'),
 ('c7',16.5,['細かい泡が','全身をつつむ'],None,.13,0,'細かい泡が、全身をつつみます。'),
 ('p17',8,['手は やさしく','なでるだけ'],None,.13,1,'手は、やさしくなでるだけです。'),
 ('d6',12.5,['シャワーで','泡を流して'],None,.13,0,'シャワーで、泡をきれいに流して。'),
 ('c5',3,['すっきり','さっぱり'],None,.13,0,'これで、すっきりさっぱり。'),
 end('c5',10,E1)]),
'2027-01-17':dict(look='line',c=MINT,s=[
 ('i1908',11.6,[T0,'車での来かた','下ノ橋のほうから'],None,.16,0,M+'車での来かた。しものはしのほうから、向かいます。'),
 ('r3',6,['橋を渡って','1つ目の信号を左'],None,.2,1,'橋を渡って、1つ目の信号を左へ。'),
 ('r3',14.6,['右に やまやさん','もうすぐです'],None,.2,0,'右に、やまやさんが見えたら、もうすぐです。'),
 ('r3',18.6,['大沢川原駐車場に','お店の分が2台'],None,.2,1,'おおさわかわら駐車場に、お店の分が2台あります。'),
 ('r4',27,['通り口から','歩いてすぐ'],None,.2,1,'あとは、通り口から歩いてすぐです。'),
 ('i1908',.3,['この白い看板が','目印です'],None,.84,0,'この白い看板が、目印です。'),
 end('p28',5,E2)]),
'2027-01-18':dict(look='line',c=YEL,s=[
 ('i1908',16.5,[T0,'はじめての日は','こんな流れ'],None,.16,0,M+'はじめての日は、こんな流れです。'),
 ('p6',30,['① 皮膚と毛を見て','ケアを決めます'],None,.13,0,'その1。皮膚と毛の状態を見て、ケアを決めます。'),
 ('a1016',17.5,['② こすらない','泡のシャンプー'],None,.13,0,'その2。こすらない、泡のシャンプーです。'),
 ('p16',2.5,['③ ブラシで','乾かします'],None,.13,0,'その3。ブラシを入れながら、乾かします。'),
 ('p13',17.5,['④ リボンをつけて','お迎えを待ちます'],None,.84,0,'その4。リボンをつけて、お迎えを待ちます。'),
 end('p14',12,E3)]),
'2027-01-21':dict(look='line',c=PINK,s=[
 ('p14',.5,[T0,'はじめての場所が','苦手な子へ'],None,.16,0,M+'はじめての場所が、苦手な子へ。'),
 ('p14',8.5,['目線を下げて','ごあいさつ'],None,.17,0,'スタッフが目線を下げて、ごあいさつします。'),
 ('p13',14.5,['おひざの上で','ひとやすみ'],None,.84,0,'おひざの上で、ひとやすみ。'),
 ('i1861',13.5,['手をそえて','支えながら'],None,.13,0,'洗うときは、手をそえて支えます。'),
 ('c7',5.5,['苦手なことは','先に教えてください'],None,.13,0,'苦手なことは、予約のときに教えてくださいね。'),
 end('p2',8,E1)]),
'2027-01-24':dict(look='line',c=YEL,s=[
 ('shelf',.3,[T0,'お店の棚を','見てみます'],None,.16,0,M+'お店の棚を、見てみます。'),
 ('phbrush',0,['歯ブラシなど','お口のケア用品'],None,.16,1,'歯ブラシなど、お口のケア用品があります。'),
 ('shelf',5,['おやつや','フードもあります'],None,.84,1,'おやつや、フードもあります。'),
 ('phspray',0,['セラミド入りの','保湿スプレー'],None,.9,1,'こちらは、セラミド入りの保湿スプレー。'),
 ('c2',3.5,['選び方は','スタッフに'],None,.84,1,'どれが合うか迷ったら、スタッフに聞いてください。'),
 end('p28',6,E2)]),
'2027-01-25':dict(look='line',c=MINT,s=[
 ('d6',14,[T0,'マイクロバブル','って なに？'],None,.16,0,M+'マイクロバブルって、なんでしょう。'),
 ('p24',13.5,['とても細かい','泡のこと'],None,.13,0,'目に見えにくいほど、とても細かい泡のことです。'),
 ('p24',2.5,['毛の間にも','とどきます'],None,.13,0,'毛の間にも、とどきます。'),
 ('p23',4.5,['だから 手で','強くこすらない'],None,.13,1,'だから、手で強くこすらずに洗えます。'),
 ('d6',3,['肌が気になる子も','ご相談ください'],None,.84,0,'肌が気になる子も、ご相談ください。'),
 end('p28',8,E3)]),
'2027-01-28':dict(look='line',c=YEL,s=[
 ('p10',33,[T0,'スタッフの手を','見てください'],None,.16,0,M+'スタッフの手を、見てください。'),
 ('a1016',5.5,['洗う手は','泡ごしに'],None,.13,0,'洗う手は、泡ごしにそっと。'),
 ('p17',13.5,['支える手は','はなさない'],None,.13,0,'支える手は、いつも体のそばに。'),
 ('p5',9,['乾かす手は','ブラシといっしょ'],None,.13,0,'乾かす手は、ブラシといっしょに。'),
 ('c2',.5,['整える手は','ゆっくり'],None,.13,0,'整える手は、ゆっくり、ていねいに。'),
 end('c5',5.5,E1)]),
'2027-01-31':dict(look='line',c=PINK,s=[
 ('i1876',5.5,[T0,'PAPA de GIGIを','3つの言葉で'],None,.16,0,M+'ぱぱでじじを、3つの言葉で。'),
 ('p10',2.5,['1つ目は','「こすらない」'],None,.84,1,'1つ目は、こすらない。泡でやさしく洗います。'),
 ('p6',20,['2つ目は','「相談できる」'],None,.84,1,'2つ目は、相談できる。皮膚や毛のこと、聞いてください。'),
 ('c2',2.5,['3つ目は','「明るい店内」'],None,.84,1,'3つ目は、明るい店内。一頭ずつ、お預かりします。'),
 ('i1908',18,['10時〜19時','水曜・不定休'],None,.84,0,'営業は10時から19時。お休みは水曜日と、不定休です。'),
 end('p27',0,E2)]),
}
def syn():
    from voicevox_core.blocking import Onnxruntime, OpenJtalk, Synthesizer, VoiceModelFile
    P='/tmp/vv/'; ort=Onnxruntime.load_once(filename=P+'voicevox_onnxruntime-linux-x64-1.17.3/lib/libvoicevox_onnxruntime.so.1.17.3')
    s=Synthesizer(ort,OpenJtalk(P+'open_jtalk_dic_utf_8-1.11'))
    with VoiceModelFile.open(P+'0.vvm') as m: s.load_voice_model(m)
    os.makedirs('wav',exist_ok=True)
    for k,v in V.items():
        for i,sc in enumerate(v['s']):
            q=s.create_audio_query(sc[6],10); q.speed_scale=1.1; q.intonation_scale=1.1; q.pre_phoneme_length=.05; q.post_phoneme_length=.08
            print(k,i,'/'.join(''.join(m.text for m in a.moras) for a in q.accent_phrases))
            open(f'wav/{k}_{i}.wav','wb').write(s.synthesis(q,10))
def txt(lines,path,y,sub,accent,col,look,first):
    n=max(len(x) for x in lines); size=60 if n<9 else 54
    f=ImageFont.truetype(FB,size*S,index=0); f2=ImageFont.truetype(FB,27*S,index=0)
    im=Image.new('RGBA',(W*S,H*S),(0,0,0,0)); d=ImageDraw.Draw(im)
    lh=int(size*S*1.3); sh2=int(27*S*1.5); tot=lh*len(lines)+(sh2*len(sub)+20*S if sub else 0); y0=int(H*S*y-tot/2)
    wmax=max([d.textlength(l,font=f) for l in lines]+[d.textlength(l,font=f2) for l in (sub or [])])
    if look=='card':
        cw=wmax/2+40*S; box=(W*S/2-cw,y0-22*S,W*S/2+cw,y0+tot+26*S)
        d.rounded_rectangle(box,28*S,fill=(86,68,116,222)); d.rounded_rectangle((box[0],box[1],box[0]+12*S,box[3]),6*S,fill=col)
        st=0
    else: st=4*S
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ds=ImageDraw.Draw(sh); t=Image.new('RGBA',im.size,(0,0,0,0)); dt=ImageDraw.Draw(t)
    for i,l in enumerate(lines):
        w=d.textlength(l,font=f); x=(W*S-w)/2; yy=y0+i*lh
        if look=='band':
            hot=accent==i or accent is None
            d.rounded_rectangle((x-26*S,yy+6*S,x+w+26*S,yy+lh-2*S),14*S,fill=col if hot else (255,255,255,236))
            dt.text((x,yy),l,font=f,fill=(58,40,72,255))
        else:
            if st: ds.text((x,yy),l,font=f,fill=(0,0,0,180),stroke_width=11*S,stroke_fill=(0,0,0,180))
            dt.text((x,yy),l,font=f,fill=col if accent==i else W1,stroke_width=st,stroke_fill=(60,30,30,255))
    for j,l in enumerate(sub or []):
        w=d.textlength(l,font=f2); x=(W*S-w)/2; yy=y0+lh*len(lines)+16*S+j*sh2
        if look=='band':
            d.rounded_rectangle((x-18*S,yy-1*S,x+w+18*S,yy+sh2-3*S),10*S,fill=(58,40,72,225)); dt.text((x,yy),l,font=f2,fill='white')
        else:
            if st: ds.text((x,yy),l,font=f2,fill=(0,0,0,190),stroke_width=8*S,stroke_fill=(0,0,0,190))
            dt.text((x,yy),l,font=f2,fill='white',stroke_width=2*S if st else 0,stroke_fill=(60,30,30,255))
    o=Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6*S)),im); Image.alpha_composite(o,t).resize((W,H),Image.LANCZOS).save(path)
Q=lambda p:f"setparams=color_primaries={p}:color_trc=bt709:colorspace=bt2020nc:range=tv,zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,zscale=t=bt709:m=bt709:r=tv,format=yuv444p"
CV=f"split[a][b];[a]{Q('bt2020')}[x];[b]{Q('bt709')}[y];[x][y]blend=all_expr='A*0.6+B*0.4',curves=all='0/0 0.10/0.075 0.5/0.49 1/1',format=yuv444p"
def pr(p,e): return subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries',e,'-of','csv=p=0',p],capture_output=True,text=True).stdout.strip().split('\n')[0]
def build(k):
    v=V[k]; wd=f'seg/{k}'; os.makedirs(wd,exist_ok=True); os.makedirs('out',exist_ok=True); T=0; st=[]; l=''
    for i,(src,ss,lines,sub,y,acc,_) in enumerate(v['s']):
        with wave.open(f'wav/{k}_{i}.wav') as f: vd=f.getnframes()/f.getframerate()
        n=math.ceil((vd+(.75 if i==len(v['s'])-1 else .42))*30); n=max(n,75); du=n/30; st.append(T); T+=du
        png=f'{wd}/t{i}.png'; txt(lines,png,y,sub,acc,v['c'],v['look'],i==0)
        if i==0: D=int(round((.5-y)*H)); ye=f"'if(lt(t,0.9),{D},if(lt(t,1.35),{D}*(1-(1-pow(1-(t-0.9)/0.45,3))),0))'"
        else: ye="'if(lt(t,0.12),(0.12-t)/0.12*60,0)'"
        if src.startswith('ph'):
            im=ImageOps.exif_transpose(Image.open(f'src/{src}.jpg')).convert('RGB'); im=ImageOps.fit(im,(W*2,H*2),Image.LANCZOS) if im.width>1500 else ImageOps.fit(im,(831,1477),Image.LANCZOS)
            im.save(f'{wd}/p{i}.png'); inp=['-loop','1','-framerate','30','-t',str(du+.2),'-i',f'{wd}/p{i}.png']
            vf=f"[0:v]scale=2880:5120:flags=lanczos,zoompan=z='1+0.05*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d=1:s=720x1280:fps=30,format=yuv444p,setsar=1[v]"
        else:
            p=f'src/{src}.mp4'; L=float(pr(p,'format=duration') or 0) or float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
            ss=max(0,min(ss,L-du-.25)); inp=['-ss',str(ss),'-t',str(du+.2),'-i',p]
            w,h=map(int,pr(p,'stream=width,height').split(',')[:2]); cs=pr(p,'stream=color_space')
            base="fps=30,setsar=1"+(","+CV if src in ('p13','p14') else ",format=yuv444p")
            if w==W and h==H: vf=f"[0:v]{base}[v]"
            else:
                fg=f"scale={W}:-2:flags=lanczos" if w>h else "null"
                vf=f"[0:v]{base},split[g][k];[g]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:3,eq=brightness=-0.10:saturation=0.7[bg];[k]{fg}[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2:format=yuv444,setsar=1[v]"
        subprocess.run(['ffmpeg','-nostdin','-v','error','-y']+inp+['-loop','1','-framerate','30','-t',str(du+.2),'-i',png,'-filter_complex',vf+f";[1:v]format=rgba[t];[v][t]overlay=x=0:y={ye}:format=yuv444,trim=end_frame={n},setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv[o]",'-map','[o]','-r','30','-c:v','libx264','-qp','0','-preset','ultrafast',f'{wd}/q{i}.mkv'],check=True)
        l+=f"file 'q{i}.mkv'\n"
    open(f'{wd}/l.txt','w').write(l); inp=[]; fl=''
    for i,s in enumerate(st):
        inp+=['-i',f'wav/{k}_{i}.wav']; ms=int((s+.1)*1000); fl+=f'[{i+1}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[a{i}];'
    N=len(st); g=f"{fl}{''.join(f'[a{i}]' for i in range(N))}amix=inputs={N}:normalize=0,apad=whole_dur={T}"
    r=subprocess.run(['ffmpeg','-nostdin','-hide_banner','-f','lavfi','-t','0.1','-i','anullsrc']+inp+['-filter_complex',g+',ebur128[o]','-map','[o]','-t',str(T),'-f','null','-'],capture_output=True,text=True).stderr
    lu=float(r.split('I:')[-1].split('LUFS')[0]); gain=-15-lu
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i',f'{wd}/l.txt']+inp+['-filter_complex',g+f",volume={gain}dB,alimiter=limit=0.84:level=false[o]",'-map','0:v','-map','[o]','-t',str(T),'-c:v','libx264','-crf','17','-preset','slow','-profile:v','high','-tune','film','-pix_fmt','yuv420p','-g','60','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-c:a','aac','-b:a','192k','-movflags','+faststart',f'out/{k}.mp4'],check=True)
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss','1.9','-i',f'out/{k}.mp4','-frames:v','1','-q:v','2',f'out/{k}.jpg'])
    json.dump(dict(sec=round(T,2),starts=st),open(f'out/{k}.json','w')); print(k,round(T,2),os.path.getsize(f'out/{k}.mp4')/1e6,round(lu,1),flush=True)
if __name__=='__main__':
    if sys.argv[1]=='syn': syn()
    else:
        for k in (V if sys.argv[1]=='all' else sys.argv[1:]): build(k)
