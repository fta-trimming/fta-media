import re,subprocess
src=open('/home/claude/fmw/tools/salon_papa_tiktok/build5.py').read()
ns={}; exec(src.split('res={}')[0],ns)
W,H=720,1280
S=ns['V']['v5']['s'];C=ns['V']['v5']['c']
cut=[0,119,208,297,416,535,744]
# 元の素材は BT.2020 の色の記録つき→BT.709 に変換（元と6:4でまぜて、赤みをおさえる）
Q=lambda p:f"setparams=color_primaries={p}:color_trc=bt709:colorspace=bt2020nc:range=tv,zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,zscale=t=bt709:m=bt709:r=tv,format=yuv444p"
CV=f"fps=30,setsar=1,split[a][b];[a]{Q('bt2020')}[x];[b]{Q('bt709')}[y];[x][y]blend=all_expr='A*0.6+B*0.4',curves=all='0/0 0.10/0.075 0.5/0.49 1/1',format=yuv444p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv[v]"
l=''
for i,(s,ss,lines,sub,y,acc,v) in enumerate(S):
    n=cut[i+1]-cut[i];ns['txt'](lines,f't{i}.png',y,sub,acc,C)
    if i==0:
        D=int(round((0.5-y)*H));e=f"'if(lt(t,0.9),{D},if(lt(t,1.35),{D}*(1-(1-pow(1-(t-0.9)/0.45,3))),0))'"
    else: e="'if(lt(t,0.12),(0.12-t)/0.12*60,0)'"
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(ss),'-t',str(n/30+.2),'-i',f'src/{s}.mp4','-loop','1','-t',str(n/30+.2),'-i',f't{i}.png','-filter_complex',f"[0:v]{CV};[1:v]format=rgba[t];[v][t]overlay=x=0:y={e}:format=yuv444:shortest=0,trim=end_frame={n}[o]",'-map','[o]','-c:v','libx264','-qp','0','-preset','ultrafast',f'q{i}.mkv'],check=True)
    l+=f"file 'q{i}.mkv'\n"
open('l.txt','w').write(l)
subprocess.run('ffmpeg -nostdin -v error -y -f concat -safe 0 -i l.txt -i 2026-12-31.mp4 -map 0:v -map 1:a -c:a copy -c:v libx264 -crf 15 -preset slow -profile:v high -tune film -pix_fmt yuv420p -g 60 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -movflags +faststart papa_1231.mp4',shell=True,check=True)
