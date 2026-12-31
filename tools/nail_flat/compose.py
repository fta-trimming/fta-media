import sys,subprocess,numpy as np,importlib
d,k,mod=sys.argv[1],sys.argv[2],sys.argv[3]
src=f'/home/claude/nail/nail_care_{k}.mp4'; out=f'nail_care_{k}_fix.mp4'; aud=f'aud_{d}.wav'
if mod=='none':
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-i',aud,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-ar','44100','-movflags','+faststart','-shortest',out],check=True)
else:
    M=importlib.import_module(mod)
    if mod=='make1': T0,T1=M.T0,M.T1
    else: T0,T1=M.T0,M.T1
    FPS=30; n=round((T1-T0)*FPS)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-i',src,'-i',aud,'-f','rawvideo','-pix_fmt','rgba','-s','1000x1080','-r','30','-i','-',
      '-filter_complex',f"[2:v]fade=in:st=0:d=0.2:alpha=1,fade=out:st={(T1-T0)-0.2:.3f}:d=0.2:alpha=1,setpts=PTS+{T0:.3f}/TB[ov];[0:v][ov]overlay=40:560:eof_action=pass[v]",
      '-map','[v]','-map','1:a','-c:v','libx264','-preset','slow','-crf','16','-profile:v','high','-pix_fmt','yuv420p','-x264-params','keyint=60:min-keyint=30',
      '-c:a','aac','-b:a','192k','-ar','44100','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(M.frame(T0+i/FPS).convert('RGBA').tobytes())
    p.stdin.close(); p.wait()
print(out)
