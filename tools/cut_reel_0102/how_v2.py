import os,wave,subprocess as sp
from PIL import Image
from playwright.sync_api import sync_playwright
D='file://'+os.getcwd()+'/';K='#2a1b14';Y='#f2d06b'
k1,k2,a,b_=[Image.open(x) for x in('k1.jpg','k2.jpg','k2a.jpg','k2b.jpg')]
c=lambda im,x,y,w,h:im.crop((x*2,y*2,(x+w)*2,(y+h)*2))
ry=[150,150+795+16]; ry=[150,957]
IM=[k1,c(k1,44,144,572,808),c(k1,624,144,572,808),c(k1,44,948,572,800),c(k1,624,948,572,800),c(k2,40,150,1160,730),c(a,40,890,1160,500),c(b_,40,890,1160,500),k1]
TX=[(['前肢 ストレート','<b>刈り方シート</b>'],'ぜんしのストレート、刈り方シートの、使い方です。'),
(['1枚目は 順番','<b>① 後ろ側 16mm</b>'],'1枚目は、刈る順番です。いちばんは、後ろ側。じゅうろくミリで、上から下へ刈ります。'),
(['<b>② 前側 16mm</b>','足先まで 浮かせて流す'],'にばんは、前側。足先まで、浮かせて流します。足を持って、刈ってもいいです。'),
(['<b>③ しっかり</b>','<b>コーミング</b>'],'さんばんは、しっかりコーミング。'),
(['④ ハサミで','<b>出ているところだけ</b>'],'よんばんは、ハサミで、出ているところだけを、整えます。'),
(['2枚目は','<b>刈る前と 仕上げ</b>'],'2枚目は、刈る前と、仕上げの写真です。仕上がりの形を、くらべてみてください。'),
(['終わったら','<b>1行書く</b>'],'終わったら、下の表に、1行書きます。日付とワンコ、使った、ミリ数です。'),
(['次に気をつける所も','<b>ひとこと</b>'],'次に気をつけるところも、ひとこと書きます。'),
(['まずは 次の1頭で','<b>使ってみる</b>'],'まずは、次のいっとうで、使ってみてください。')]
from voicevox_core.blocking import Onnxruntime,OpenJtalk,Synthesizer,VoiceModelFile
V='/tmp/vv/';s=Synthesizer(Onnxruntime.load_once(filename=V+'voicevox_onnxruntime-linux-x64-1.17.3/lib/libvoicevox_onnxruntime.so.1.17.3'),OpenJtalk(V+'open_jtalk_dic_utf_8-1.11'))
with VoiceModelFile.open(V+'15.vvm') as m:s.load_voice_model(m)
L=[]
for i,t in enumerate(TX):
  q=s.create_audio_query(t[1],13);q.speed_scale=1.12;print(''.join(m.text for p in q.accent_phrases for m in p.moras));open(f'how/{i}.wav','wb').write(s.synthesis(q,13))
  w=wave.open(f'how/{i}.wav');L.append(round(w.getnframes()/w.getframerate()+.6,2))
with sync_playwright() as p:
  br=p.chromium.launch(executable_path='/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args=['--allow-file-access-from-files']);g=br.new_page(viewport={'width':1080,'height':1920})
  for i,t in enumerate(TX):
    IM[i].convert('RGB').save(f'how/s{i}.png')
    open('y.html','w').write(f'''<meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;background:{K};font-family:"Noto Sans CJK JP";color:#fff;text-align:center;position:relative}}</style><div style="position:absolute;top:110px;width:100%;color:{Y};font-size:38px;font-weight:700">LINEのプレゼント｜シートの使い方</div><div style="position:absolute;left:40px;top:190px;width:1000px;height:1120px;border-radius:28px;background:#f3ede3 url({D}how/s{i}.png) center/contain no-repeat;border:6px solid {Y};padding:12px;background-origin:content-box"></div><div style="position:absolute;top:1350px;width:100%;font-size:86px;font-weight:900;line-height:1.35">{"<br>".join(x.replace("<b>",f'<b style="color:{Y}">') for x in t[0])}</div><div style="position:absolute;top:1690px;width:100%;color:#d8c8b8;font-size:30px;font-weight:700">トイプードルの前肢 ストレート 刈り方シート ｜ 藤原とりみんぐ堂</div>''')
    g.goto(D+'y.html');g.wait_for_timeout(300);g.screenshot(path=f'how/f{i}.png')
n=len(L);inp=[];fc=''
for i,l in enumerate(L):inp+=['-loop','1','-framerate','30','-t',str(l),'-i',f'how/f{i}.png'];fc+=f'[{i}:v]setsar=1,format=yuv420p,fade=t=in:st=0:d=0.2[v{i}];'
for i in range(n):inp+=['-i',f'how/{i}.wav']
fc+=''.join(f'[v{i}]' for i in range(n))+f'concat=n={n}:v=1:a=0[v];'+''.join(f'[{n+i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay=200|200,apad,atrim=0:{L[i]}[a{i}];' for i in range(n))+''.join(f'[a{i}]' for i in range(n))+f'concat=n={n}:v=0:a=1,loudnorm=I=-16:TP=-1.5[a]'
sp.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-preset','slow','-crf','18','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','160k','-movflags','+faststart','straight_tsukaikata_v2.mp4'],check=True);print(sum(L))
