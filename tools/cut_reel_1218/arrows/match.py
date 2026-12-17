import cv2,numpy as np,glob,json
refs=sorted(glob.glob('q_*.png'))
def thumb(f): 
    g=cv2.cvtColor(cv2.resize(f,(72,128),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY).astype(np.float32)
    g=g[20:108]  # 字幕の帯あたりも入るが、そのまま
    return (g-g.mean())/(g.std()+1e-6)
R={p:thumb(cv2.imread(p)) for p in refs}
best={p:(-9,None,None) for p in refs}
for src in ['r1','r2','r3','r4','ref']:
    cap=cv2.VideoCapture(f'../src/{src}.mp4'); i=0
    while True:
        ok,f=cap.read()
        if not ok: break
        if i%3==0:
            t=thumb(f)
            for p in refs:
                s=float((t*R[p]).mean())
                if s>best[p][0]: best[p]=(s,src,i/30)
        i+=1
for p in refs: print(p,best[p])
