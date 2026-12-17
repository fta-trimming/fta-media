# 参考の矢印を、なめらか（歪みなし）な線にする。向き＝矢じりのある側へ
import cv2,numpy as np,json
from scipy.interpolate import splprep,splev
R=json.load(open('arrows_raw.json'))
def pinkmask(q):
    ref=cv2.resize(cv2.imread(q),(720,1280),interpolation=cv2.INTER_AREA); hsv=cv2.cvtColor(ref,cv2.COLOR_BGR2HSV)
    m=(((hsv[...,0]>158)|(hsv[...,0]<6))&(hsv[...,1]>110)&(hsv[...,2]>140)).astype(np.uint8)
    return cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
Q={'A':'q_a1_19.0.png','B':'q_a1_33.0.png','C':'q_a1_49.8.png','D':'q_a2_9.6.png','E':'q_a2_30.0.png','F':'q_a2_34.3.png','G':'q_a2_50.8.png'}
def arclen(p): return np.concatenate([[0],np.cumsum(np.hypot(*np.diff(p,axis=0).T))])
def smooth(p,s_per=60,n=120):
    L=arclen(p); keep=np.r_[True,np.diff(L)>0]; p=p[keep]
    tck,_=splprep([p[:,0],p[:,1]],s=len(p)*s_per,k=3); u=np.linspace(0,1,n); x,y=splev(u,tck); return np.c_[x,y]
out={}
for k,q in Q.items():
    m=pinkmask(q)
    if k=='F':
        # 矢印がハサミで途切れているので、行ごとの真ん中で1本にする（上→下）
        A=np.array(R['F']['A']); pts=np.array([(645,294),(645,450),(632,640),(600,800),(545,880),(500,905)],float)
        path=cv2.transform(pts[None],A)[0]
        tck,_=splprep([path[:,0],path[:,1]],s=0,k=3); x,y=splev(np.linspace(0,1,200),tck); path=np.c_[x,y]
    else:
        path=np.array(R[k]['raw'],float)
    # 矢じり側＝はしの周りにピンクが多い方
    def dens(pt):
        x,y=int(pt[0]),int(pt[1]); return int(m[max(0,y-28):y+28,max(0,x-28):x+28].sum())
    rule={'A':lambda p:p[1],'B':lambda p:p[0],'C':lambda p:-p[0],'D':lambda p:p[1],'E':lambda p:p[1],'F':lambda p:p[1],'G':lambda p:p[1]}[k]
    if rule(path[0])>rule(path[-1]): path=path[::-1]
    # 矢じりの部分（最後の 55px）を外す
    L=arclen(path); body=path[L<=L[-1]-55]
    if k=='D':
        # V字：上 → いちばん左下の角 → 右（矢じり）。角はとがったまま、線はまっすぐに
        i=int(np.argmin(body[:,0])); v=body[i]; body=body[:]; 
        j=int(np.argmax(body[:,0])); body=body[:j+1]
        out[k]=dict(lead=[body[0].tolist(),v.tolist()],arrow=np.linspace(v,body[-1],30).tolist())
    else:
        out[k]=dict(arrow=smooth(body,90 if k in 'AG' else 40).tolist())
    out[k].update(src=R[k]['src'],t=R[k]['t'])
json.dump(out,open('arrows.json','w'))
# 確認
tl=[]
for k in Q:
    o=out[k]; cap=cv2.VideoCapture(f"../src/{o['src']}.mp4"); cap.set(cv2.CAP_PROP_POS_FRAMES,int(round(o['t']*30))); ok,f=cap.read()
    if 'lead' in o: cv2.polylines(f,[np.int32(o['lead'])],False,(90,30,255),14)
    p=np.int32(o['arrow']); cv2.polylines(f,[p],False,(90,30,255),14)
    a,b=np.array(o['arrow'][-6]),np.array(o['arrow'][-1]); d=(b-a)/np.linalg.norm(b-a)
    nrm=np.array([-d[1],d[0]]); tip=b+d*30
    cv2.fillPoly(f,[np.int32([tip,b-d*10+nrm*26,b-d*10-nrm*26])],(90,30,255))
    ref=cv2.resize(cv2.imread(Q[k]),(720,1280))
    tl.append(np.hstack([cv2.resize(ref,(240,427)),cv2.resize(f,(240,427))]))
tl.append(np.zeros_like(tl[0]))
cv2.imwrite('smooth.jpg',np.vstack([np.hstack(tl[i:i+4]) for i in (0,4)]))
