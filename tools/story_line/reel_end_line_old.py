#!/usr/bin/env python3
# リールの最後に「使い方動画はLINE登録で見られます」を足す（声：VOICEVOX 青山龍星）
# 使い方: python3 reel_end.py <fta|cut> <合言葉> <使い方動画.mp4> <リール.mp4> <出力.mp4> [始まりの秒=8]
import sys,os,subprocess,html,re
from playwright.sync_api import sync_playwright
acc,kw,how,src,out=sys.argv[1:6]; ss=sys.argv[6] if len(sys.argv)>6 else '8'
C={'fta':('#24402f','#f6d77a'),'cut':('#2a1b14','#f2d06b')}[acc]; e=html.escape
X,Y,W,H=390,600,300,490; wav=out+'.wav'; png=out+'.png'; V=os.environ.get('VV','/tmp/vv/')
from voicevox_core.blocking import Onnxruntime,OpenJtalk,Synthesizer,VoiceModelFile
s=Synthesizer(Onnxruntime.load_once(filename=V+'voicevox_onnxruntime-linux-x64-1.17.3/lib/libvoicevox_onnxruntime.so.1.17.3'),OpenJtalk(V+'open_jtalk_dic_utf_8-1.11'))
with VoiceModelFile.open(V+'15.vvm') as m: s.load_voice_model(m)
q=s.create_audio_query('シートの使い方動画は、公式ライン、ふじわらとりみんぐどうの登録で見られます。',13); q.speed_scale=1.12
print(''.join(m.text for p in q.accent_phrases for m in p.moras)); open(wav,'wb').write(s.synthesis(q,13))
d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',wav])); n=round((d+1.0)*30); T=n/30
def lufs(f): return float(re.findall(r'I:\s+(-[\d.]+) LUFS',subprocess.run(['ffmpeg','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
gain=lufs(src)-lufs(wav)
H_=f'''<meta charset=utf-8><style>*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1920px;font-family:'Noto Sans CJK JP';color:#fff;position:relative;text-align:center}}
.a{{position:absolute;left:80px;right:80px}}.f{{position:absolute;left:{X-12}px;top:{Y-12}px;width:{W+24}px;height:{H+24}px;border:12px solid #fff;border-radius:36px}}</style>
<div class=a style="top:236px;font-size:48px;font-weight:700">プレゼントシートの</div>
<div class=a style="top:318px;background:{C[1]};color:{C[0]};border-radius:26px;padding:16px 0 24px;white-space:nowrap;font-size:80px;font-weight:900;line-height:1.22">使い方動画は<br>LINE登録で見られます</div>
<div class=f></div>
<div class=a style="top:1146px;background:#fff;color:{C[0]};border-radius:34px;padding:28px 20px 32px">
<div style="font-size:40px;font-weight:700">公式LINE「藤原とりみんぐ堂」を登録して</div>
<div style="font-size:64px;font-weight:900;line-height:1.35;margin-top:4px">「<span style="background:linear-gradient(transparent 62%,{C[1]} 62%)">{e(kw)}</span>」と送る</div>
<div style="font-size:34px;font-weight:500;margin-top:8px">LINEのID検索：@fujiwaratrim</div></div>'''
with sync_playwright() as p:
    x='/opt/pw-browsers/chromium'; b=p.chromium.launch(**({'executable_path':x} if os.path.isfile(x) else {})); g=b.new_page(viewport={'width':1080,'height':1920}); g.set_content(H_); g.evaluate('document.fonts.ready'); g.screenshot(path=png,omit_background=True); b.close()
D=float(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=duration','-of','csv=p=0',src]).decode().strip().strip(','))
fc=(f'[0:v]fps=30,setsar=1,format=yuv420p[v0];[0:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{D},asetpts=PTS-STARTPTS[a0];'
 f'color=c={C[0]}:s=1080x1920:r=30:d={T}[bg];[1:v]fps=30,scale={W}:-2:flags=lanczos,crop={W}:{H}:0:14,setsar=1[h];[bg][h]overlay={X}:{Y}[x];[x][2:v]overlay=0:0,trim=end_frame={n},fade=t=in:st=0:d=0.2,setsar=1,format=yuv420p[v1];'
 f'[3:a]volume={gain}dB,aresample=48000,aformat=channel_layouts=stereo,adelay=300|300,apad,atrim=0:{T}[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]')
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-ss',ss,'-t',str(T+1),'-i',how,'-i',png,'-i',wav,'-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-preset','slow','-crf','15','-pix_fmt','yuv420p','-x264-params','keyint=60:min-keyint=30','-c:a','aac','-b:a','192k','-movflags','+faststart',out],check=True)
os.remove(png); os.remove(wav); print(out,'もと',D,'足した秒',T)
