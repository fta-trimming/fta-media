import subprocess as S
dur=lambda f:float(S.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
# (元, 元の開始, 元の長さ)
seg=[('n2.mp4',18.75,2.45),('n2.mp4',4.9,2.2),('n2.mp4',29.6,2.6),('n2.mp4',36.4,3.1),('n3.mp4',36.6,5.6)]
gap=[.12,.18,.2,.25,.9]; lead=.05
inp=[];fc=[];tot=0;aud=[]
for i,(f,s,l) in enumerate(seg,1):
    n=round((lead+dur(f'v{i}.wav')+gap[i-1])*30); d=n/30
    S.run(['ffmpeg','-v','error','-y','-ss',str(s),'-t',str(l),'-i',f,'-i',f'c{i}.png','-filter_complex',f'[0:v]setpts=(PTS-STARTPTS)*{d/l},fps=30,tpad=stop_mode=clone:stop_duration=1[a];[a][1:v]overlay=0:0,format=yuv420p','-frames:v',str(n),'-an','-c:v','libx264','-qp','0','-preset','ultrafast',f's{i}.mp4'],check=True)
    aud.append((tot+lead,f'v{i}.wav')); tot+=d; print(i,n,round(d/l,2))
open('l.txt','w').write(''.join(f"file 's{i}.mp4'\n" for i in range(1,6)))
a=[];g=''
for k,(t,f) in enumerate(aud): a+=['-i',f]; g+=f'[{k+1}:a]aresample=48000,adelay={int(t*1000)}:all=1[x{k}];'
g+=''.join(f'[x{k}]' for k in range(5))+f'amix=inputs=5:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,apad,atrim=0:{tot},aresample=48000[a]'
S.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','l.txt',*a,'-filter_complex',g,'-map','0:v','-map','[a]','-c:v','libx264','-preset','slow','-crf','16','-profile:v','high','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','sample.mp4'],check=True)
print(tot)
