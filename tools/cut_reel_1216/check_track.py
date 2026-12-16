import cv2, numpy as np, sys
from track import track, read_frames, SRC, CWS, content_mask
segs=[('L',127,133,1.0),('R',186,192,1.0),('L',14,30,2.0),('R',12,28,2.0),('L',78,90,2.0),('R',62,74,2.0),('L',48,64,2.0),('R',92,108,2.0)]
rows=[]
for s,t0,t1,sp in segs:
    need,x,cen,lo,hi=track(SRC[s],t0,t1,sp)
    _,fr=read_frames(SRC[s],t0,t1,sp)
    idx=np.linspace(0,len(need)-1,10).astype(int); tiles=[]
    for i in idx:
        im=fr[need[i]].copy(); xi=int(x[i])
        ov=im.copy(); m=cv2.resize(content_mask(im),(720,1280),interpolation=cv2.INTER_NEAREST); ov[m>0]=(0,200,0)
        im=cv2.addWeighted(im,0.75,ov,0.25,0)
        cv2.rectangle(im,(xi,0),(xi+CWS-1,1279),(0,255,255),10)
        tiles.append(cv2.resize(im,(144,256),interpolation=cv2.INTER_AREA))
    row=np.hstack(tiles); cv2.putText(row,f'{s} {t0}',(5,25),0,0.8,(0,0,255),2); rows.append(row)
cv2.imwrite('out/track_a.jpg',np.vstack(rows[:4])); cv2.imwrite('out/track_b.jpg',np.vstack(rows[4:]))
