import subprocess as sp
T=13.866667
sp.run(['ffmpeg','-v','error','-y','-i','後肢_さらっと版リール.mp4','-i','s3a.mp4','-filter_complex',f"[0:v]trim=0:{T},setpts=PTS-STARTPTS,fps=30,setsar=1,format=yuv420p[a];[1:v]trim={T-11.333333:.4f}:{T-11.333333+1.5:.4f},setpts=PTS-STARTPTS,fps=30,setsar=1,format=yuv420p[b];[a][b]concat=n=2:v=1:a=0[v];[0:a]atrim=0:{T},afade=t=out:st={T-.1}:d=0.1,apad=pad_dur=1.5[s]",'-map','[v]','-map','[s]','-c:v','libx264','-preset','slow','-crf','16','-profile:v','high','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','reel_yt.mp4'],check=True)
for p in ('1','2'):
    sp.run(['ffmpeg','-v','error','-y','-i','reel_yt.mp4','-c:v','libx265','-preset','slow','-b:v','3800k','-x265-params',f'pass={p}:log-level=error','-tag:v','hvc1','-pix_fmt','yuv420p']+(['-an','-f','null','/dev/null'] if p=='1' else ['-c:a','aac','-b:a','160k','-movflags','+faststart','cut_tt.mp4']),check=True)
