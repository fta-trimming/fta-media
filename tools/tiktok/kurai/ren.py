import json,sys,subprocess as S
from playwright.sync_api import sync_playwright
J=json.load(open('t.json'));T=J['T'];E=J['end'];N=round(E*30);E=N/30
h=open('ov.html').read().replace('__T__',json.dumps(T)).replace('__E__',str(E))
D='/mnt/user-data/uploads/FTA保管/FTA元素材/'
A=D+'生産性研究部門/2026年10月/10月22日/カルーセル・note_IMG_1777.mp4';B=D+'カット中心/2026年10月/10月31日/リール_足先バリカン_元の動画.mov';C=D+'カット中心/2026年10月/10月30日/リール_815029328.433157.mp4'
cut=[0,T[2],T[5],T[8],E];src=[(A,1),(A,9),(B,float(sys.argv[2]) if len(sys.argv)>2 else 8),(C,28)]
f=[round(c*30) for c in cut]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1920});g.set_content(h);g.wait_for_timeout(400)
    if sys.argv[1]=='test':
        for i,t in enumerate([1.0,2.6,4.2,5.9,7.6,9.5,11.1,12.9,14.9,18.5]):
            g.evaluate(f'draw({t})');g.screenshot(path=f'q{i}.png',omit_background=True)
            k=max(j for j in range(4) if t>=cut[j]);S.run(['ffmpeg','-v','error','-y','-ss',str(src[k][1]+t-cut[k]),'-i',src[k][0],'-i',f'q{i}.png','-filter_complex','[0:v]scale=1080:1920:flags=lanczos,format=gbrp,colorchannelmixer=rr=.36:gg=.40:bb=.37[a];[a][1:v]overlay','-frames:v','1',f'q{i}.jpg'],check=True)
        sys.exit()
    fc='';inp=[]
    for i,(s,o) in enumerate(src):
        n=f[i+1]-f[i];inp+=['-ss',str(o),'-t',str(n/30+1),'-i',s]
        fc+=f'[{i}:v]fps=30,scale=1080:1920:flags=lanczos,trim=end_frame={n},setpts=PTS-STARTPTS,setsar=1,format=gbrp,colorchannelmixer=rr=.36:gg=.40:bb=.37[b{i}];'
    fc+='[b0][b1][b2][b3]concat=n=4:v=1:a=0[bg];[bg][4:v]overlay=format=auto,format=yuv420p[v];'
    fc+=f'[5:a]aresample=48000,loudnorm=I=-15:TP=-1.5:LRA=11,apad,atrim=0:{E},aresample=48000[a]'
    x=S.Popen(['ffmpeg','-v','error','-y',*inp,'-f','image2pipe','-framerate','30','-c:v','png','-i','-','-i','voice.wav','-filter_complex',fc,'-map','[v]','-map','[a]','-frames:v',str(N),'-c:v','libx264','-preset','slow','-crf','16','-profile:v','high','-tune','film','-c:a','aac','-b:a','192k','-movflags','+faststart','out.mp4'],stdin=S.PIPE)
    for i in range(N):
        g.evaluate(f'draw({i/30})');x.stdin.write(g.screenshot(omit_background=True))
    x.stdin.close();x.wait();print(N,E)
