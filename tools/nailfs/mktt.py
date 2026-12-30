s=open('bz.html').read();z=open('ze.html').read()
# 前足は最新（細い毛が落ちる）に
def fn(t):
    a=t.index("function leg(p){");b=t.index("\nfunction sci(",a);return t[a:b]
s=s.replace(fn(s),fn(z))
new=r'''
S.t1=(p,T,t)=>{s.add(leg({stray:sg(p,.12,.62)}));const q=ez(p);setcam(V(lp(3.6,2.4,q),lp(3.4,2.5,q),lp(13.2,11.0,q)),V(0,lp(2.5,2.3,q),0),30);return()=>pop(t,.75,800,900,()=>bub('また…？'))};
S.t2=(p,T,t)=>{s.add(leg({stray:1}));const g=sg(t,.55,.85);if(g>.02)for(const k of[1.32,1.4])s.add(ring(.5,k,0xe07a2a,g));const q=ez(p);setcam(V(1.8,lp(2.4,1.7,q),lp(11,8.9,q)),V(0,1.75,0),30);return()=>LB(t,.75,540,1660,'ここで 出やすい','o',72)};
S.t3=(p,T,t,D)=>{const h=D*.46,on=t<h,sw=(t%.62)/.6,f=sg(t,h,h+.55);s.add(leg({stray:on?.12:f,comb:0}));const c=comb(),e=sg(t,h-.05,h+.3),y=on?lp(.45,2.1,ez(cl(sw))):lp(2.1,2.8,e);c.position.set(0,y,on?2.0:lp(2.0,4.6,e));c.rotation.x=-.12;s.add(c);setcam(V(5.6,3.6,9.8),V(0,2.05,0),31);return()=>{LB(t,.2,540,1660,'表面だけ なでている','w',62,h);LB(t,h+.3,540,1660,'落ちた毛が そろわない','o',66)}};
S.t4=(p,T,t,D)=>{const d=D*.36,cb=sg(t,d,d+.9);s.add(leg({stray:lp(.8,0,cb),comb:cb,frontOnly:true}));s.add(ring(.4,1.5,0xf0b52e,sg(t,.02,.3)));if(t>d-.35){const c=comb(),k=sg(t,d-.05,d+.95),inn=1-sg(t,d-.35,d-.05);c.position.set(0,lp(.3,.62,k),lp(1.4,2.0,k)+inn*2);c.rotation.x=lp(.25,-.1,k);s.add(c)}const q=sg(t,d-.4,d+.5);setcam(V(lp(1.2,6.0,q),lp(2.0,2.9,q),lp(10.6,8.9,q)),V(0,1.85,0),30);return()=>{LB(t,.1,540,1660,'落ちる所','y',76,d-.02);LB(t,d+.35,540,1660,'根元から 引き出す','y',72)}};
S.t5=(p,T,t,D)=>{const c0=.1,c1=D-.75,F0=(t-c0)/(c1-c0),dn=sg(t,c1+.02,c1+.4);s.add(leg({comb:1-dn,stray:0,frontOnly:true,cut:cl(F0)*1.12,cutF:Math.max(0,F0)*1.12,cutT:t,short:dn,sec:o=>t-(c0+(1-o)/1.12*(c1-c0))}));if(t<c1+.3){const a=lp(1.2,-1.35,cl((t-c0+.1)/(c1-c0+.1))),k=sci(.05+.17*Math.abs(Math.sin(t*11))),w=new THREE.Group(),R=1.62+sg(t,c1,c1+.3)*2.4;k.scale.setScalar(.72);k.rotation.set(-1.15,0,Math.PI);w.position.set(Math.sin(a)*R+Math.cos(a)*.54,.62,Math.cos(a)*R-Math.sin(a)*.54);w.rotation.y=a;w.add(k);s.add(w)}setcam(V(3.4,3.2,10.4),V(0,1.9,0),30);return()=>LB(t,.15,540,1690,'出てきた毛を カット','y',68)};
S.t6=(p,T,t)=>{s.add(leg({stray:0}));s.add(ring(.4,1.2,0xf0b52e,sg(t,.05,.35)));const q=ez(p);setcam(V(lp(3.4,2.4,q),2.8,lp(12.2,11,q)),V(0,2.2,0),30);return()=>{pop(t,.15,820,1010,()=>check(1.4));LB(t,.55,540,1690,'仕上がりが 崩れにくい','y',66)}};
// TikTok用：上に大きな題、下に細い帯
function band(a,b,sub,t){cx.fillStyle='#24402f';cx.fillRect(0,0,W,590);cx.fillRect(0,1790,W,130);cx.fillStyle=Y;cx.fillRect(0,590,W,10);cx.textAlign='center';const k=cl(t/.22),q=1+1.6*Math.pow(k-1,3)+.6*Math.pow(k-1,2);cx.save();cx.translate(540,360);cx.scale(.9+.1*q,.9+.1*q);const L=(s,y,c,m)=>{let z=m;F(900,z);while(cx.measureText(s).width>990)F(900,--z);cx.fillStyle=c;cx.fillText(s,0,y)};L(a,-62,'#fff',112);L(b,104,Y,150);cx.restore();if(sub){F(700,36);cx.fillStyle='#cfe4d6';cx.fillText(sub,540,550)}F(700,34);cx.fillStyle='#fff';cx.textAlign='center';cx.fillText('@fta_trimming　　模式図',540,1866)}
window.frameTT=(k,u,t,D,T,a,b,sub,ty='image/png',q)=>{gbg();const ov=k[0]=='t'?S[k](t/D,T,t,D):S[k](u,T);s.updateMatrixWorld(true);addOutlines(s);r.render(s,cam);cx.setTransform(1,0,0,1,0,0);cx.globalAlpha=1;const dy=k[0]=='t'?0:42;cx.drawImage(document.getElementById('c'),0,dy);cx.save();cx.translate(0,dy);ov();cx.restore();cx.globalAlpha=1;band(a,b,sub,t);return document.getElementById('o').toDataURL(ty,q)};
'''
s=s.replace("await document.fonts.ready;window.__ready=true;",new+"await document.fonts.ready;window.__ready=true;")
s=s.replace("540,1712,'1か月に1回'","540,1688,'1か月に1回'")
open('tt.html','w').write(s)
