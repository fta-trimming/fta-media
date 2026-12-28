import json,wave,sys,math,subprocess,os
from playwright.sync_api import sync_playwright
L=[]
for i in range(8):
    w=wave.open(f'v{i}.wav'); L.append(math.ceil((w.getnframes()/w.getframerate()+(.95 if i==7 else .45))*30)/30)
open('p.html','w').write(open('index.html').read().replace('__L__',json.dumps(L)))
S=[sum(L[:i]) for i in range(8)]; T=sum(L); N=round(T*30); print(L,T,N)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--allow-file-access-from-files']); g=b.new_page(viewport={'width':1080,'height':1920}); g.goto('file:///home/claude/papa/p.html'); g.wait_for_timeout(800)
    if sys.argv[1]=='test':
        for i,t in enumerate([3.8,S[1]+3.3,S[2]+.9,S[2]+2.7,S[3]+1.2,S[4]+3.6,S[6]+2,S[7]+3]):
            g.evaluate(f'setT({t})'); g.screenshot(path=f'k{i}.png')
        subprocess.run('ffmpeg -v error -y -i k%d.png -vf scale=480:-2,tile=4x2 -frames:v 1 ksheet.png',shell=True)
    else:
        f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','slow','-crf','16','-profile:v','high','-pix_fmt','yuv420p','-vf','scale=in_range=pc:out_range=tv','-g','60','vid.mp4'],stdin=subprocess.PIPE)
        for n in range(N):
            g.evaluate(f'setT({n/30+.001})'); f.stdin.write(g.screenshot(type='jpeg',quality=97))
        f.stdin.close(); f.wait()
        inp=[];fl=[]
        for i in range(8): inp+=['-i',f'v{i}.wav']; ms=int((S[i]+.15)*1000); fl.append(f'[{i+1}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={ms}|{ms}[a{i}]')
        subprocess.run(['ffmpeg','-v','error','-y','-i','vid.mp4']+inp+['-filter_complex',';'.join(fl)+';'+''.join(f'[a{i}]' for i in range(8))+f'amix=inputs=8:normalize=0,loudnorm=I=-16:TP=-1.5,aresample=48000,apad[o]','-map','0:v','-map','[o]','-t',str(T),'-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','tiktok.mp4'],check=True)
    b.close()
