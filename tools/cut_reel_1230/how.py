import os,wave,subprocess as sp
from playwright.sync_api import sync_playwright
D='file://'+os.getcwd()+'/'
K='#2a1b14';Y='#f2d06b'
h=open('sheet.html').read()
row="<tr>"+"".join('<td style="height:66px;border:2px solid #231a17;background:#fff"></td>' for _ in range(6))+"</tr>"
w=lambda t:f'<td style="height:66px;border:2px solid #231a17;background:#fff;color:#1b4fb0;font-size:28px;text-align:center">{t}</td>'
f1="<tr>"+"".join(w(t) for t in ['12/30','トイプードル','10mm','16mm','','前側をもう少し浮かせる'])+"</tr>"
f2="<tr>"+"".join(w(t) for t in ['12/30','トイプードル','10mm','16mm','<b style="color:#e8562a;font-size:40px">○</b>','前側をもう少し浮かせる'])+"</tr>"
P=h.split('page-break-after:always')
SC=[('karikata page1',None,'1',0,0,1.0,['足先ふっくら','<b>刈り方シート</b>'],'足先ふっくら、刈り方シートの、使い方です。'),
('1ページ目',None,'1',0,90,1.25,['1ページ目は','<b>刈る順番</b>'],'1ページ目は、刈る順番です。ひざまでは、じゅうミリ。ひざからは、下に流します。'),
('1ページ目',None,'1',0,850,1.25,['ひざから下は','<b>16mm</b>'],'ひざから下は、じゅうろくミリ。後ろ側は、しっかり。前側は、足先まで、浮かせて刈ります。'),
('2ページ目',f1,'2',0,700,1.0,['1頭ごとに','<b>1行書く</b>'],'2ページ目の記録に、1頭ごとに、1行書きます。日付、ワンコ、ひざまでと、ひざから下の、ミリ数。'),
('2ページ目',f2,'2',0,700,1.0,['ふっくらしたら','<b>○をつける</b>'],'足先がふっくらしたら、マル。次に気をつける所も、ひとこと書きます。'),
('',None,'1',0,0,1.0,['まずは 次の1頭で','<b>書いてみる</b>'],'まずは、次のいっとうで、書いてみてください。')]
from voicevox_core.blocking import Onnxruntime,OpenJtalk,Synthesizer,VoiceModelFile
V='/tmp/vv/'; s=Synthesizer(Onnxruntime.load_once(filename=V+'voicevox_onnxruntime-linux-x64-1.17.3/lib/libvoicevox_onnxruntime.so.1.17.3'),OpenJtalk(V+'open_jtalk_dic_utf_8-1.11'))
with VoiceModelFile.open(V+'15.vvm') as m: s.load_voice_model(m)
os.makedirs('how',exist_ok=True); L=[]
for i,sc in enumerate(SC):
  q=s.create_audio_query(sc[7],13); q.speed_scale=1.12; open(f'how/{i}.wav','wb').write(s.synthesis(q,13))
  ww=wave.open(f'how/{i}.wav'); L.append(round(ww.getnframes()/ww.getframerate()+0.6,2))
with sync_playwright() as p:
  br=p.chromium.launch(args=['--allow-file-access-from-files']); pg=br.new_page(viewport={'width':1240,'height':1754})
  for i,sc in enumerate(SC):
    hh=h if not sc[1] else h.replace(row,sc[1],1)
    open('x.html','w').write(hh); pg.goto(D+'x.html'); pg.wait_for_timeout(300)
    y=0 if sc[2]=='1' else 1754
    pg.set_viewport_size({'width':1240,'height':3508}); pg.screenshot(path=f'how/s{i}.png',clip={'x':0,'y':y,'width':1240,'height':1754})
  g=br.new_page(viewport={'width':1080,'height':1920})
  for i,sc in enumerate(SC):
    z=sc[5]; cw=960; ch=1080
    img=f'background-image:url({D}how/s{i}.png);background-size:{1240*z*cw/1240}px auto;background-position:{-sc[3]*z*cw/1240}px {-sc[4]*z*cw/1240}px'
    html=f'''<meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;background:{K};font-family:"Noto Sans CJK JP";color:#fff;text-align:center;position:relative}}</style>
<div style="position:absolute;top:120px;width:100%;color:{Y};font-size:38px;font-weight:700">LINEのプレゼント｜シートの使い方</div>
<div style="position:absolute;left:60px;top:200px;width:{cw}px;height:{ch}px;border-radius:28px;background-color:#f3ede3;background-repeat:no-repeat;{img};border:6px solid {Y}"></div>
<div style="position:absolute;top:1340px;width:100%;font-size:86px;font-weight:900;line-height:1.35">{"<br>".join(x.replace("<b>",f'<b style="color:{Y}">') for x in sc[6])}</div>
<div style="position:absolute;top:1680px;width:100%;color:#d8c8b8;font-size:30px;font-weight:700">トイプードルの後肢 足先ふっくら 刈り方シート ｜ 藤原とりみんぐ堂</div>'''
    open('y.html','w').write(html); g.goto(D+'y.html'); g.wait_for_timeout(300); g.screenshot(path=f'how/f{i}.png')
inp=[];fc=''
for i,l in enumerate(L):
  inp+=['-loop','1','-framerate','30','-t',str(l),'-i',f'how/f{i}.png']
  fc+=f'[{i}:v]scale=1080:1920,setsar=1,format=yuv420p,fade=t=in:st=0:d=0.2[v{i}];'
na=len(L)
for i in range(na): inp+=['-i',f'how/{i}.wav']
fc+=''.join(f'[v{i}]' for i in range(na))+f'concat=n={na}:v=1:a=0[v];'
fc+=''.join(f'[{na+i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay=200|200,apad,atrim=0:{L[i]}[a{i}];' for i in range(na))+''.join(f'[a{i}]' for i in range(na))+f'concat=n={na}:v=0:a=1,loudnorm=I=-16:TP=-1.5[a]'
sp.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-preset','slow','-crf','18','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','160k','-movflags','+faststart','ashisaki_tsukaikata.mp4'],check=True)
print(L,sum(L))
