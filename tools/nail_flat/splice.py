import sys,subprocess,numpy as np,wave,json,os
sys.path.insert(0,'/home/claude/nailfs'); import build_fs as B
TTS='/home/claude/fta-media/tools/voicevox/tts_voices.py'
MAP={'2027-01-09':1,'2027-01-12':2,'2027-01-14':3,'2027-01-16':4,'2027-01-19':5,'2027-01-21':6}
SR=24000
def rd(p):
    w=wave.open(p); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32); assert w.getframerate()==SR; return a
def mp4aud(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar',str(SR),'-f','s16le','-'],capture_output=True); return np.frombuffer(r.stdout,np.int16).astype(np.float32)
def find(big,small):
    n=1<<int(np.ceil(np.log2(len(big)+len(small))))
    c=np.fft.irfft(np.fft.rfft(big,n)*np.conj(np.fft.rfft(small,n)),n)[:len(big)-len(small)]
    return int(np.argmax(c))
res={}
for d,k in MAP.items():
    src=f'/home/claude/nail/nail_care_{k}.mp4'
    if len(sys.argv)>1 and d not in sys.argv[1:]: continue
    A=mp4aud(src); out=A.copy(); info=[]
    for i,s in enumerate(B.V[d][1]):
        if not('爪切' in s['voice'] or '狼爪' in s['voice']): continue
        old=rd(f'/home/claude/nailfs/aud/{d}_{i}.wav')
        new_p=f'new_{d}_{i}.wav'; subprocess.run(['python3',TTS,s['voice'],new_p,'1.15','aoyama'],check=True)
        new=rd(new_p)
        off=find(A,old)
        # gain match
        g=np.sqrt(np.mean(A[off:off+len(old)]**2)/max(np.mean(old**2),1))
        out[off:off+len(old)]=0
        end=min(len(out),off+len(new)); out[off:end]=new[:end-off]*g
        info.append((i,round(off/SR,2),round(len(old)/SR,2),round(len(new)/SR,2),round(float(g),3)))
    res[d]=info; print(d,info)
    o=f'aud_{d}.wav'; w=wave.open(o,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.clip(out,-32768,32767).astype(np.int16).tobytes()); w.close()
json.dump(res,open('splice.json','w'))
