import json,subprocess as sp
T=json.load(open('tf.json'));i=[];f=[]
for n,x in enumerate(T):
    i+=['-i',f"fv/v{x['k']}.wav"];f.append(f"[{n}]adelay={int((x['t0']+.35)*1000)}:all=1,apad[a{n}]")
d=T[-1]['t0']+T[-1]['d']
fc=';'.join(f)+';'+''.join(f'[a{n}]' for n in range(len(T)))+f"amix={len(T)}:normalize=0,atrim=0:{d},loudnorm=I=-16:TP=-1.5"
sp.run(['ffmpeg','-v','error','-y',*i,'-filter_complex',fc,'-ar','48000','fv/aud.wav'],check=True)
