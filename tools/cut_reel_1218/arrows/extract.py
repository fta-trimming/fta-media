# 参考動画の矢印（ピンク）を取り出し、元の動画の座標に移して、なめらかな線にする
import cv2,numpy as np,json
from skimage.morphology import skeletonize
from scipy.interpolate import splprep,splev
from collections import deque
M=[('A','q_a1_19.0.png','r1',43.8),('B','q_a1_33.0.png','r1',80.0),('C','q_a1_49.8.png','r2',10.2),('D','q_a2_9.6.png','r2',98.2),
   ('E','q_a2_30.0.png','r3',64.2),('F','q_a2_34.3.png','r3',101.6),('G','q_a2_50.8.png','r3',182.3)]
out={}
for key,q,s,t in M:
    ref=cv2.resize(cv2.imread(q),(720,1280),interpolation=cv2.INTER_AREA)
    cap=cv2.VideoCapture(f'../src/{s}.mp4'); cap.set(cv2.CAP_PROP_POS_FRAMES,int(round(t*30))); ok,src=cap.read()
    hsv=cv2.cvtColor(ref,cv2.COLOR_BGR2HSV)
    pink=(((hsv[...,0]>158)|(hsv[...,0]<6))&(hsv[...,1]>110)&(hsv[...,2]>140)).astype(np.uint8)
    pink=cv2.morphologyEx(pink,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(pink); k=1+np.argmax(st[1:,4]); pink=(lab==k).astype(np.uint8)
    # ref → src の位置合わせ（ピンクと字幕の帯は外す）
    msk=np.full((1280,720),255,np.uint8); msk[cv2.dilate(pink,np.ones((25,25),np.uint8))>0]=0
    orb=cv2.ORB_create(4000); g1=cv2.cvtColor(ref,cv2.COLOR_BGR2GRAY); g2=cv2.cvtColor(src,cv2.COLOR_BGR2GRAY)
    k1,d1=orb.detectAndCompute(g1,msk); k2,d2=orb.detectAndCompute(g2,None)
    mt=sorted(cv2.BFMatcher(cv2.NORM_HAMMING,crossCheck=True).match(d1,d2),key=lambda m:m.distance)[:600]
    p1=np.float32([k1[m.queryIdx].pt for m in mt]); p2=np.float32([k2[m.trainIdx].pt for m in mt])
    A,inl=cv2.estimateAffinePartial2D(p1,p2,ransacReprojThreshold=4)
    sc=float(np.hypot(A[0,0],A[1,0]))
    # 骨にして、いちばん長い道
    sk=skeletonize(pink>0); ys,xs=np.nonzero(sk); P=set(zip(xs.tolist(),ys.tolist()))
    nb=lambda p:[(p[0]+dx,p[1]+dy) for dx in(-1,0,1) for dy in(-1,0,1) if (dx or dy) and (p[0]+dx,p[1]+dy) in P]
    def bfs(a):
        D={a:0};par={a:None};Q=deque([a])
        while Q:
            u=Q.popleft()
            for v in nb(u):
                if v not in D: D[v]=D[u]+1;par[v]=u;Q.append(v)
        far=max(D,key=D.get); return far,par
    a0=next(iter(P)); e1,_=bfs(a0); e2,par=bfs(e1)
    path=[];u=e2
    while u: path.append(u);u=par[u]
    path=np.array(path[::-1],float)  # e1→e2
    out[key]=dict(src=s,t=t,scale=sc,inliers=int(inl.sum()),raw=path.tolist(),A=A.tolist())
    # 確認画像
    vis=src.copy(); pp=cv2.transform(path[None],A)[0]
    for a,b in zip(pp,pp[1:]): cv2.line(vis,tuple(map(int,a)),tuple(map(int,b)),(0,0,255),4)
    cv2.circle(vis,tuple(map(int,pp[0])),12,(0,255,0),-1); cv2.circle(vis,tuple(map(int,pp[-1])),12,(255,0,0),-1)
    cv2.imwrite(f'map_{key}.png',np.hstack([cv2.resize(ref,(360,640)),cv2.resize(vis,(360,640))]))
    print(key,round(sc,3),int(inl.sum()),len(path))
json.dump(out,open('arrows_raw.json','w'))
