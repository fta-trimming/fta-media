# 音割れチェック：float で読み、0dBFS近い(>=0.995)サンプル数・最大値・true peak・ラウドネスを出す
import sys,subprocess,numpy as np,json,re
f=sys.argv[1]
raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout
a=np.frombuffer(raw,dtype=np.float32).reshape(-1,2)
pk=float(np.abs(a).max()); clip=int((np.abs(a)>=0.995).sum())
# 連続した頭打ち（3サンプル以上同じ値）
m=np.abs(a[:,0]); flat=int(((m[1:-1]>0.9)&(np.abs(np.diff(a[:,0]))[1:]<1e-6)&(np.abs(np.diff(a[:,0]))[:-1]<1e-6)).sum())
r=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
I=re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]; TP=re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1]
print(json.dumps({'file':f.split('/')[-1],'samplePeak':round(pk,4),'nearClip(>=0.995)':clip,'flatTops':flat,'LUFS':I,'truePeak_dBTP':TP}))
