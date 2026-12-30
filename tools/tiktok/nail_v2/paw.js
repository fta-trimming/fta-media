// FTA 爪シリーズ用 3Dの足（トイプードル・前肢）。オリジナルのモデル。
import * as THREE from 'three';

export function makeRenderer(canvas, W, H){
  const r=new THREE.WebGLRenderer({canvas,antialias:true,preserveDrawingBuffer:true});
  r.setSize(W,H,false); r.shadowMap.enabled=true; r.shadowMap.type=THREE.PCFSoftShadowMap;
  r.toneMapping=THREE.ACESFilmicToneMapping; r.toneMappingExposure=1.0; r.outputColorSpace=THREE.SRGBColorSpace;
  return r;
}

function rand(seed){let s=seed;return()=>{s=(s*16807)%2147483647;return (s-1)/2147483646;};}

let _woodTex=null;
export function woodFloor(){
  if(_woodTex){const m=new THREE.Mesh(new THREE.PlaneGeometry(120,120),new THREE.MeshStandardMaterial({map:_woodTex,roughness:.85}));m.rotation.x=-Math.PI/2;m.rotation.z=Math.PI/2;m.receiveShadow=true;return m;}
  const wc=document.createElement('canvas');wc.width=1024;wc.height=1024;const w=wc.getContext('2d');const R=rand(7);
  const BR=globalThis.STYLE==='bright';
  for(let i=0;i<8;i++){const y=i*128;const b=BR?[238+((i*37)%10),228+((i*23)%8),210+((i*11)%8)]:[112+((i*37)%26),70+((i*23)%16),42+((i*11)%10)];w.fillStyle=`rgb(${b})`;w.fillRect(0,y,1024,128);
    for(let k=0;k<70;k++){w.strokeStyle=`rgba(40,22,10,${BR?0.02+R()*0.05:0.04+R()*0.12})`;w.lineWidth=1+R()*2;w.beginPath();const yy=y+R()*128;w.moveTo(0,yy);for(let x=0;x<=1024;x+=48)w.lineTo(x,yy+Math.sin(x/90+k)*3);w.stroke();}
    w.fillStyle=BR?'rgba(120,90,60,.35)':'rgba(20,10,5,.6)';w.fillRect(0,y,1024,3);}
  const t=new THREE.CanvasTexture(wc);t.colorSpace=THREE.SRGBColorSpace;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(3,3);t.anisotropy=8;_woodTex=t;
  const m=new THREE.Mesh(new THREE.PlaneGeometry(120,120),new THREE.MeshStandardMaterial({map:t,roughness:.85}));
  m.rotation.x=-Math.PI/2;m.rotation.z=Math.PI/2;m.receiveShadow=true;return m;
}

// 先が細くなる、曲がった爪
export function nailGeo(points, r0=0.085){
  const curve=new THREE.CatmullRomCurve3(points);const N=48,M=20;const pos=[],idx=[];
  const frames=curve.computeFrenetFrames(N,false);
  for(let i=0;i<=N;i++){const t=i/N;const p=curve.getPointAt(t);const rr=r0*Math.pow(1-t,0.75)+0.006;
    for(let j=0;j<=M;j++){const a=j/M*Math.PI*2;const n=frames.normals[i].clone().multiplyScalar(Math.cos(a)*rr*1.15).add(frames.binormals[i].clone().multiplyScalar(Math.sin(a)*rr*0.85));pos.push(p.x+n.x,p.y+n.y,p.z+n.z);}}
  for(let i=0;i<N;i++)for(let j=0;j<M;j++){const a=i*(M+1)+j,b=a+M+1;idx.push(a,b,a+1,b,b+1,a+1);}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setIndex(idx);g.computeVertexNormals();return g;
}


// 毛皮（シェル法）：少しずつ外にずらした層を重ねて、短いふわふわの毛に見せる
let _furTex=null;
function furTex(){ if(_furTex) return _furTex; const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d');const im=x.createImageData(512,512);const R=rand(99);
  for(let i=0;i<512*512;i++){const v=Math.floor(R()*255);im.data[i*4]=v;im.data[i*4+1]=v;im.data[i*4+2]=v;im.data[i*4+3]=255;}x.putImageData(im,0,0);
  _furTex=new THREE.CanvasTexture(c);_furTex.wrapS=_furTex.wrapT=THREE.RepeatWrapping;_furTex.magFilter=THREE.NearestFilter;_furTex.minFilter=THREE.NearestFilter;return _furTex;}
let _softBump=null;
function softBump(){if(_softBump)return _softBump;const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d');x.fillStyle='#808080';x.fillRect(0,0,256,256);const R=rand(5);
  for(let i=0;i<500;i++){const px=R()*256,py=R()*256,r=6+R()*14;const g=x.createRadialGradient(px,py,0,px,py,r);g.addColorStop(0,'rgba(255,255,255,.25)');g.addColorStop(1,'rgba(128,128,128,0)');x.fillStyle=g;x.beginPath();x.arc(px,py,r,0,7);x.fill();}
  _softBump=new THREE.CanvasTexture(c);_softBump.wrapS=_softBump.wrapT=THREE.RepeatWrapping;_softBump.repeat.set(3,3);return _softBump;}
export function furShell(geo, color, opts={}){
  if(globalThis.STYLE==='bright'){const m=new THREE.Mesh(geo,new THREE.MeshPhysicalMaterial({color:new THREE.Color(color===0xecc391?0xc98850:color),roughness:0.85,sheen:1.0,sheenRoughness:0.6,sheenColor:new THREE.Color(0xfff1df),bumpMap:softBump(),bumpScale:0.6}));m.castShadow=true;m.receiveShadow=true;const gr=new THREE.Group();gr.add(m);return gr;}
  const layers=opts.layers??(globalThis.FUR_LAYERS||28), len=opts.len??0.09, rep=opts.rep??60;const grp=new THREE.Group();
  const base=new THREE.Mesh(geo,new THREE.MeshStandardMaterial({color:new THREE.Color(color).multiplyScalar(0.55),roughness:1}));base.castShadow=true;base.receiveShadow=true;grp.add(base);
  for(let i=1;i<=layers;i++){const h=i/layers;
    const m=new THREE.ShaderMaterial({transparent:true,depthWrite:i<3,side:THREE.FrontSide,
      uniforms:{tex:{value:furTex()},h:{value:h},len:{value:len},rep:{value:rep},col:{value:new THREE.Color(color)},ldir:{value:new THREE.Vector3(3,7,6).normalize()},glowPos:{value:opts.glowPos||new THREE.Vector3(99,99,99)},glowR:{value:opts.glowR||0.0}},
      vertexShader:`uniform float h;uniform float len;varying vec2 vUv;varying vec3 vN;varying vec3 vW;void main(){vUv=uv;vec3 p=position+normal*h*len;p.y-=h*h*len*0.35;vec4 w=modelMatrix*vec4(p,1.);vW=w.xyz;vN=normalize(mat3(modelMatrix)*normal);gl_Position=projectionMatrix*viewMatrix*w;}`,
      fragmentShader:`uniform sampler2D tex;uniform float h;uniform float rep;uniform vec3 col;uniform vec3 ldir;uniform vec3 glowPos;uniform float glowR;varying vec2 vUv;varying vec3 vN;varying vec3 vW;
        void main(){float n=texture2D(tex,vUv*rep).r;if(n<h*0.9+0.08)discard;float d=max(dot(vN,ldir),0.);float hemi=0.55+0.45*vN.y;
          vec3 c=col*(0.5+0.5*h)*(0.62+0.5*d)*(0.85+0.3*hemi);
          if(glowR>0.){float g=1.-smoothstep(0.,glowR,distance(vW,glowPos));c=mix(c,vec3(1.,0.28,0.16),g*0.75);}
          gl_FragColor=vec4(pow(c,vec3(1./1.0)),1.);}`});
    const sh=new THREE.Mesh(geo,m);sh.renderOrder=i;grp.add(sh);}
  return grp;
}

export const COLORS={fur:0xd8a26c,furDark:0xb98250,nail:0x8f8378,nailDark:0x2b2220,quick:0xd8485a};

// ふわふわの毛（小さな玉をたくさん）
function furBlobs(group, sampler, count, seed, sizeMin, sizeMax, color){
  const R=rand(seed);const geo=new THREE.IcosahedronGeometry(1,2);
  const mat=new THREE.MeshStandardMaterial({color,roughness:1});
  const im=new THREE.InstancedMesh(geo,mat,count);im.castShadow=true;im.receiveShadow=true;
  const m=new THREE.Matrix4(),q=new THREE.Quaternion(),sc=new THREE.Vector3(),col=new THREE.Color();
  for(let i=0;i<count;i++){const p=sampler(R);const s=sizeMin+R()*(sizeMax-sizeMin);sc.set(s,s*(0.85+R()*0.3),s);q.setFromEuler(new THREE.Euler(R()*6,R()*6,R()*6));m.compose(p,q,sc);im.setMatrixAt(i,m);
    col.set(color).offsetHSL((R()-0.5)*0.02,(R()-0.5)*0.08,(R()-0.5)*0.12);im.setColorAt(i,col);}
  group.add(im);return im;
}

// 足を作る。opt.nailLen: 0（短い）〜1（長い）、curl: 巻き爪、cut: 切った後、dark: 黒い爪、dewclaw: 狼爪、pads: 肉球
export function makePaw(opt={}){
  const nailLen=opt.nailLen??1, spread=opt.spread??0.2, push=opt.push??0;
  const g=new THREE.Group();const C=opt.color??0xecc391;
  const prof=[];for(let k=0;k<=40;k++){const y=k/40*5.0;let r;if(y<0.5){const u=y/0.5;r=0.5+0.34*Math.sin(Math.acos(1-u));}else{const u=Math.min(1,(y-0.5)/1.3);r=0.84-(0.84-0.56)*(u*u*(3-2*u));}prof.push(new THREE.Vector2(Math.max(0.001,r),y));}
  prof.unshift(new THREE.Vector2(0.0,0));prof.push(new THREE.Vector2(0.0,5.0));
  const legG=new THREE.LatheGeometry(prof,56);legG.scale(1.08,1,0.92);
  const leg=furShell(legG,C,{len:0.1,rep:70});leg.position.set(0,0.12,-0.12);g.add(leg);
  const padM=new THREE.MeshStandardMaterial({color:0x3d2c29,roughness:.55});
  if(opt.pads){const pd=opt.padDeform||0;const pm=padM.clone();pm.color.lerp(new THREE.Color(0x9a2b2b),(opt.padRed||0)*(pd>0?1:0));const mp=new THREE.Mesh(new THREE.SphereGeometry(0.36,32,20),pm);mp.scale.set(1.15+0.35*pd,0.35-0.08*pd,0.8+0.3*pd);mp.rotation.z=0.25*pd;mp.rotation.y=0.3*pd;mp.position.set(0.06*pd,0.06,-0.05-0.04*pd);g.add(mp);g.userData.mpad=mp;}
  const nailCol=opt.dark?COLORS.nailDark:COLORS.nail;
  const nailMat=new THREE.MeshPhysicalMaterial({color:nailCol,roughness:.3,clearcoat:.7});
  const toes=[];const xs=[-0.57,-0.19,0.19,0.57];
  xs.forEach((x,i)=>{const sgn=x<0?-1:1;const out=(Math.abs(x)>0.3?1:0.4)*sgn;
    const tg=new THREE.Group();tg.position.set(x*(1+spread*0.35),0.28,0.5);tg.rotation.y=out*spread*0.5;tg.rotation.x=-push*0.18;
    const toe=furShell(new THREE.SphereGeometry(0.25,40,28),C,{len:0.07,rep:28});toe.scale.set(0.9,1.0,1.3);tg.add(toe);
    if(opt.pads){const pd=opt.padDeform||0;const pr=opt.padRed||0;const pm=padM.clone();pm.color.lerp(new THREE.Color(0x9a2b2b),pr*(i===2||pd>0?1:0.3));pm.emissive=new THREE.Color(0x600000);pm.emissiveIntensity=pr*(i===2||pd>0?0.8:0.2);
      const tp=new THREE.Mesh(new THREE.SphereGeometry(0.17,24,16),pm);const uneven=[1.0,-0.6,0.8,-1.0][i];
      tp.scale.set(1.0+0.5*pd,0.55-0.2*pd+0.12*pd*uneven,1.1+0.35*pd);tp.rotation.z=0.4*pd*uneven;tp.rotation.x=0.25*pd*uneven;tp.position.set(0.05*pd*uneven,-0.25-0.02*pd,0.04-0.05*pd);tg.add(tp);tg.userData.tpad=tp;}
    let pts;
    const L=0.12+0.42*nailLen;const drop=0.28*Math.min(1,0.4+nailLen*0.6);
    const longC=new THREE.CatmullRomCurve3([new THREE.Vector3(0,0.02,0.24),new THREE.Vector3(0,0.0,0.26+L*0.45),new THREE.Vector3(0,-drop*0.38,0.26+L*0.85),new THREE.Vector3(0,-drop,0.26+L)]);
    const curlC=new THREE.CatmullRomCurve3([new THREE.Vector3(0,0.02,0.24),new THREE.Vector3(0,0.06,0.6),new THREE.Vector3(0,-0.16,0.9),new THREE.Vector3(0,-0.45,0.86),new THREE.Vector3(0,-0.46,0.5),new THREE.Vector3(0,-0.28,0.16)]);
    const cm=opt.curl===true?1:(opt.curlMix??0);
    pts=[];for(let j=0;j<=7;j++){const a=longC.getPointAt(j/7),b=curlC.getPointAt(j/7);pts.push(a.lerp(b,cm));}
    const geo=nailGeo(pts,0.08);
    if(opt.cut){ // 先を平らに切った形：長さを短くして先を太いまま止める
      const c2=[new THREE.Vector3(0,0.02,0.24),new THREE.Vector3(0,0.0,0.36),new THREE.Vector3(0,-0.04,0.44)];
      const cg=nailGeoBlunt(c2,0.08);const n=new THREE.Mesh(cg,nailMat);n.castShadow=true;tg.add(n);tg.userData.tipLocal=c2[2].clone();
    } else if(opt.breakIdx===i && (opt.breakT||0)>0.001){ // 折れる爪：途中で割れて、先が落ちる
      const bt=opt.breakT;const SPL=0.55;const curve=new THREE.CatmullRomCurve3(pts);
      const baseG=nailGeoRange(curve,0.08,0,SPL);const b=new THREE.Mesh(baseG,nailMat);b.castShadow=true;tg.add(b);
      const sp=curve.getPointAt(SPL);
      // ギザギザの割れ目
      const shardM=new THREE.MeshStandardMaterial({color:0xf7f0e2,roughness:.6});
      for(let k=0;k<5;k++){const sh=new THREE.Mesh(new THREE.ConeGeometry(0.018,0.06,6),shardM);const a=k/5*Math.PI*2;sh.position.set(sp.x+Math.cos(a)*0.035,sp.y+Math.sin(a)*0.03,sp.z+0.01);sh.rotation.x=Math.PI/2;tg.add(sh);}
      const tipG=nailGeoRange(curve,0.08,SPL,1,sp);const tipM=new THREE.Mesh(tipG,nailMat);tipM.castShadow=true;
      const piv=new THREE.Group();piv.position.copy(sp);piv.add(tipM);
      const f=Math.min(1,Math.max(0,(bt-0.25)/0.75));const ff=f*f;
      piv.rotation.x=0.25*Math.min(1,bt/0.25)+1.3*ff;piv.rotation.z=0.7*ff;piv.position.y=sp.y-ff*(sp.y+0.27);piv.position.z=sp.z+0.5*f;piv.position.x=sp.x+0.18*f;
      tg.add(piv);tg.userData.tipLocal=sp.clone();tg.userData.breakLocal=sp.clone();
    } else {const nail=new THREE.Mesh(geo,nailMat);nail.castShadow=true;tg.add(nail);tg.userData.tipLocal=pts[pts.length-1].clone();}
    g.add(tg);toes.push(tg);
  });
  if(opt.dewclaw){const dg=new THREE.Group();dg.position.set(-0.62,1.05,0.15);dg.rotation.y=-0.9;
    const dt=furShell(new THREE.SphereGeometry(0.16,32,20),C,{len:0.06,rep:20});dt.scale.set(0.9,1,1.2);dg.add(dt);
    const dp=[new THREE.Vector3(0,0,0.14),new THREE.Vector3(0,0,0.34),new THREE.Vector3(0,-0.15,0.48),new THREE.Vector3(0,-0.3,0.42)];
    const dn=new THREE.Mesh(nailGeo(dp,0.06),nailMat);dg.add(dn);dg.userData.tipLocal=dp[3].clone();g.add(dg);g.userData.dew=dg;}
  g.userData.toes=toes;return g;
}

export function nailGeoRange(curve,r0,a,b,origin){
  const N=30,M=20;const pos=[],idx=[];const frames=curve.computeFrenetFrames(60,false);
  for(let i=0;i<=N;i++){const t=a+(b-a)*i/N;const p=curve.getPointAt(t);const fi=Math.min(60,Math.round(t*60));const rr=r0*Math.pow(1-t,0.75)+0.006;
    for(let j=0;j<=M;j++){const an=j/M*Math.PI*2;const n=frames.normals[fi].clone().multiplyScalar(Math.cos(an)*rr*1.15).add(frames.binormals[fi].clone().multiplyScalar(Math.sin(an)*rr*0.85));let x=p.x+n.x,y=p.y+n.y,z=p.z+n.z;if(origin){x-=origin.x;y-=origin.y;z-=origin.z;}pos.push(x,y,z);}}
  for(let i=0;i<N;i++)for(let j=0;j<M;j++){const q=i*(M+1)+j,w=q+M+1;idx.push(q,w,q+1,w,w+1,q+1);}
  const c0=pos.length/3;const p0=curve.getPointAt(a);pos.push(p0.x-(origin?origin.x:0),p0.y-(origin?origin.y:0),p0.z-(origin?origin.z:0));for(let j=0;j<M;j++)idx.push(c0,j+1,j);
  const c1=pos.length/3;const p1=curve.getPointAt(b);pos.push(p1.x-(origin?origin.x:0),p1.y-(origin?origin.y:0),p1.z-(origin?origin.z:0));for(let j=0;j<M;j++)idx.push(c1,N*(M+1)+j,N*(M+1)+j+1);
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setIndex(idx);g.computeVertexNormals();return g;
}
export function nailGeoBlunt(points,r0=0.08){
  const curve=new THREE.CatmullRomCurve3(points);const N=24,M=20;const pos=[],idx=[];const frames=curve.computeFrenetFrames(N,false);
  for(let i=0;i<=N;i++){const t=i/N;const p=curve.getPointAt(t);const rr=r0*(1-0.25*t);
    for(let j=0;j<=M;j++){const a=j/M*Math.PI*2;const n=frames.normals[i].clone().multiplyScalar(Math.cos(a)*rr*1.15).add(frames.binormals[i].clone().multiplyScalar(Math.sin(a)*rr*0.85));pos.push(p.x+n.x,p.y+n.y,p.z+n.z);}}
  for(let i=0;i<N;i++)for(let j=0;j<M;j++){const a=i*(M+1)+j,b=a+M+1;idx.push(a,b,a+1,b,b+1,a+1);}
  // ふた
  const end=curve.getPointAt(1);const ci=pos.length/3;pos.push(end.x,end.y,end.z);for(let j=0;j<M;j++){idx.push(ci,N*(M+1)+j,N*(M+1)+j+1);}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setIndex(idx);g.computeVertexNormals();return g;
}

// 指1本の断面（横から）：透ける爪・中のクイック（赤）・末節骨
export function makeToeSection(opt={}){
  const len=opt.nailLen??0.5;const g=new THREE.Group();const C=opt.color??0xecc391;
  // 指の肉（半分に切った形）
  const toe=furShell(new THREE.SphereGeometry(0.9,48,32),C,{len:0.12,rep:40});toe.scale.set(0.85,1.0,1.25);toe.position.set(0,0.9,0);g.add(toe);
  const pad=new THREE.Mesh(new THREE.SphereGeometry(0.6,32,20),new THREE.MeshStandardMaterial({color:0x3d2c29,roughness:.55}));pad.scale.set(1,0.4,1.1);pad.position.set(0,0.2,-0.1);g.add(pad);
  // 骨
  const bone=new THREE.Mesh(new THREE.CapsuleGeometry(0.16,0.9,8,24),new THREE.MeshStandardMaterial({color:0xece6dc,roughness:.5}));bone.rotation.x=Math.PI/2;bone.position.set(0,1.0,0.25);g.add(bone);
  const L=0.6+1.6*len;const drop=0.55+0.5*len;
  const pts=[new THREE.Vector3(0,1.1,0.9),new THREE.Vector3(0,1.12,0.9+L*0.45),new THREE.Vector3(0,1.1-drop*0.45,0.9+L*0.85),new THREE.Vector3(0,1.1-drop,0.9+L)];
  const nail=new THREE.Mesh(nailGeo(pts,0.34),new THREE.MeshPhysicalMaterial({color:0xb3a79b,roughness:.2,transparent:true,opacity:0.5,clearcoat:1,depthWrite:false}));nail.renderOrder=-1;g.add(nail);
  // クイック：爪の長さに合わせて伸びる
  const qL=0.35+0.55*(opt.quickLen??len);
  const q=[new THREE.Vector3(0,1.08,0.55),new THREE.Vector3(0,1.1,0.9+L*0.45*qL),new THREE.Vector3(0,1.1-drop*0.45*qL,0.9+L*0.85*qL)];
  const quick=new THREE.Mesh(nailGeo(q,0.2),new THREE.MeshStandardMaterial({color:0xd8485a,roughness:.4,emissive:0x5a0010,emissiveIntensity:.4}));g.add(quick);
  g.userData={pts,q,quickTip:q[2].clone(),nailTip:pts[3].clone()};return g;
}

const _glowTex={};
export function glowSprite(color='rgba(255,70,40,', size=0.5){
  const BLEND=globalThis.STYLE==='bright'?THREE.NormalBlending:THREE.AdditiveBlending;
  if(_glowTex[color]){const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:_glowTex[color],blending:BLEND,depthWrite:false,depthTest:false,transparent:true}));sp.scale.set(size,size,1);sp.renderOrder=999;return sp;}
  const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');const rg=x.createRadialGradient(64,64,0,64,64,64);
  rg.addColorStop(0,color+'.9)');rg.addColorStop(.35,color+'.45)');rg.addColorStop(1,color+'0)');x.fillStyle=rg;x.fillRect(0,0,128,128);
  _glowTex[color]=new THREE.CanvasTexture(c);const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:_glowTex[color],blending:BLEND,depthWrite:false,depthTest:false,transparent:true}));sp.scale.set(size,size,1);sp.renderOrder=999;return sp;
}

export function standardLights(s){
  const BRL=globalThis.STYLE==='bright';s.add(new THREE.HemisphereLight(0xfffaf2,BRL?0xcdb79c:0x3a2a22,BRL?1.5:0.85));
  const key=new THREE.DirectionalLight(0xfff0e0,2.2);key.position.set(3,7,6);key.castShadow=true;key.shadow.mapSize.set(2048,2048);
  Object.assign(key.shadow.camera,{left:-4,right:4,top:6,bottom:-3});key.shadow.radius=5;key.shadow.bias=-0.0005;s.add(key);
  const rim=new THREE.DirectionalLight(0xffd9a0,1.3);rim.position.set(-4,3,-5);s.add(rim);
}

let _bgTex=null;
export function darkBg(s){
  if(_bgTex){s.background=_bgTex;return;}
  const bg=document.createElement('canvas');bg.width=4;bg.height=512;const g=bg.getContext('2d');
  const gr=g.createLinearGradient(0,0,0,512);if(globalThis.STYLE==='bright'){gr.addColorStop(0,'#fdf3d2');gr.addColorStop(.6,'#f9e9b8');gr.addColorStop(1,'#f3dc9c');}else{gr.addColorStop(0,'#2f2320');gr.addColorStop(.55,'#231a17');gr.addColorStop(1,'#140e0c');}g.fillStyle=gr;g.fillRect(0,0,4,512);
  _bgTex=new THREE.CanvasTexture(bg);_bgTex.colorSpace=THREE.SRGBColorSpace;s.background=_bgTex;
}

// 人の手（模式図）：grip 0＝開く、1＝握る。足の横から回して持つ。
export function makeHand(grip=0){
  const g=new THREE.Group();const skin=new THREE.MeshStandardMaterial({color:0xe9b892,roughness:.5});
  const sleeve=new THREE.MeshStandardMaterial({color:0x3a2a24,roughness:.8});
  
  // 手首から腕：手のひらの「指と反対側」からつながる、平たい楕円の1つの形（段差なし）
  // 手のひらから腕まで、1つのなめらかな形（つなぎ目なし）
  const ap=[];for(let k=0;k<=60;k++){const x=-0.4+k/60*3.4;let r;
    if(x<-0.28){const u=(x+0.4)/0.12;r=0.37*Math.sin(Math.min(1,u)*Math.PI/2);}
    else if(x<0.15){r=0.37;}else if(x<0.65){const u=(x-0.15)/0.5;r=0.37-0.08*(u*u*(3-2*u));}
    else{r=0.29+0.06*Math.min(1,(x-0.65)/1.2);}
    ap.push(new THREE.Vector2(Math.max(0.001,r),x+0.4));}
  ap.unshift(new THREE.Vector2(0.0,0));ap.push(new THREE.Vector2(0.0,3.4));
  const armG=new THREE.LatheGeometry(ap,48);armG.translate(0,-0.4,0);armG.rotateZ(-Math.PI/2);armG.scale(1,1.0,0.55);
  const arm=new THREE.Mesh(armG,skin);g.add(arm);
  const slG=new THREE.CapsuleGeometry(0.38,1.4,8,24);slG.rotateZ(Math.PI/2);slG.scale(1,1,0.75);const sl=new THREE.Mesh(slG,sleeve);sl.position.set(2.6,-0.02,0);g.add(sl);
  const ys=[0.25,0.085,-0.085,-0.25];const lens=[[0.24,0.19,0.15],[0.27,0.21,0.16],[0.25,0.2,0.15],[0.2,0.16,0.13]];
  ys.forEach((y,f)=>{let parent=new THREE.Group();parent.position.set(-0.3,y,0.12);parent.rotation.y=-0.15+grip*0.55;g.add(parent);
    lens[f].forEach((L,k)=>{const r=0.095-k*0.01;const seg=new THREE.Mesh(new THREE.CapsuleGeometry(r,L,6,16),skin);seg.rotation.z=Math.PI/2;seg.position.x=-L/2;parent.add(seg);
      const nx=new THREE.Group();nx.position.x=-L-0.01;nx.rotation.y=grip*(0.85+k*0.1);parent.add(nx);parent=nx;});});
  let tp=new THREE.Group();tp.position.set(0.28,-0.18,0.16);tp.rotation.y=Math.PI-0.2-grip*0.5;tp.rotation.z=0.25;g.add(tp);
  [0.24,0.19].forEach((L,k)=>{const seg=new THREE.Mesh(new THREE.CapsuleGeometry(0.1,L,6,16),skin);seg.rotation.z=Math.PI/2;seg.position.x=-L/2;tp.add(seg);const nx=new THREE.Group();nx.position.x=-L-0.01;nx.rotation.y=-grip*0.8;tp.add(nx);tp=nx;});
  return g;
}

// 犬の全身（トイプードル・横向き・模式図）。頭は +x。navel＝おへその位置
export function makeDog(opt={}){
  const g=new THREE.Group();const C=opt.color??0xecc391;const L=opt.layers??16;
  const add=(geo,pos,sc,rot)=>{const m=furShell(geo,C,{len:0.09,rep:50,layers:L});m.position.set(...pos);if(sc)m.scale.set(...sc);if(rot)m.rotation.set(...rot);g.add(m);return m;};
  add(new THREE.SphereGeometry(1,48,32),[0,2.1,0],[1.45,0.82,0.78]);           // 胴
  add(new THREE.SphereGeometry(0.62,40,28),[1.05,2.45,0],[1,1,0.95]);           // 胸
  add(new THREE.SphereGeometry(0.62,40,28),[1.75,3.35,0],[1,0.95,0.92]);        // 頭
  add(new THREE.SphereGeometry(0.42,32,24),[2.28,3.15,0],[1.05,0.78,0.8]);      // マズル
  add(new THREE.SphereGeometry(0.38,32,24),[1.62,3.0,0.52],[0.6,1.25,0.5]);     // 耳
  add(new THREE.SphereGeometry(0.38,32,24),[1.62,3.0,-0.52],[0.6,1.25,0.5]);
  add(new THREE.CylinderGeometry(0.34,0.42,0.9,24),[1.4,2.85,0],null,[0,0,-0.7]); // 首
  add(new THREE.SphereGeometry(0.32,28,20),[-1.6,2.85,0]);                      // しっぽ
  const nose=new THREE.Mesh(new THREE.SphereGeometry(0.1,20,14),new THREE.MeshStandardMaterial({color:0x1a1210,roughness:.4}));nose.position.set(2.68,3.22,0);g.add(nose);
  const eyeM=new THREE.MeshStandardMaterial({color:0x111111,roughness:.2});[0.3,-0.3].forEach(z=>{const e=new THREE.Mesh(new THREE.SphereGeometry(0.075,16,12),eyeM);e.position.set(2.15,3.5,z);g.add(e);});
  // 脚（4本）：肩・腰を軸に動かせる。0＝前の手前、1＝前の奥、2＝後ろの手前、3＝後ろの奥
  const legs=[];
  [[0.95,0.42],[0.95,-0.42],[-0.95,0.42],[-0.95,-0.42]].forEach(([x,z],i)=>{
    const lg=new THREE.Group();lg.position.set(x,1.82,z);g.add(lg);
    const m1=furShell(new THREE.CylinderGeometry(0.24,0.28,1.75,24),C,{len:0.09,rep:50,layers:L});m1.position.set(0,-0.87,0);lg.add(m1);
    const m2=furShell(new THREE.SphereGeometry(0.3,28,20),C,{len:0.09,rep:50,layers:L});m2.position.set(0.08,-1.66,0);m2.scale.set(1.2,0.55,1.0);lg.add(m2);
    if(i===0)lg.rotation.x=-(opt.legOut||0);
    legs.push(lg);});
  g.userData.legs=legs;
  g.userData.navel=new THREE.Vector3(0.15,1.32,0);
  return g;
}

// 明るい版：形のふちに細い茶色の線（背景・床と同化しないように）
const _olMats={};
function olMat(w){if(_olMats[w])return _olMats[w];const m=new THREE.MeshBasicMaterial({color:0x3a271d,side:THREE.BackSide});
  m.onBeforeCompile=sh=>{sh.vertexShader=sh.vertexShader.replace('#include <begin_vertex>','vec3 transformed = position + normalize(normal) * '+w.toFixed(4)+';');};m.customProgramCacheKey=()=>'ol'+w;_olMats[w]=m;return m;}
export function addOutlines(root,w=0.012){const list=[];root.traverse(o=>{if(!o.isMesh||o.userData.isOl||o.userData.ol||o.userData.noOutline)return;const g=o.geometry;if(!g||g.type==='PlaneGeometry'||!g.attributes.normal)return;const mt=Array.isArray(o.material)?o.material[0]:o.material;if(!mt||mt.transparent||mt.blending===THREE.AdditiveBlending)return;if(mt.clearcoat>0)return;if(mt.color){const c=mt.color;if(c.r+c.g+c.b>2.4)return;}list.push(o);});
  for(const o of list){const sc=new THREE.Vector3();o.getWorldScale(sc);const ww=w/Math.max(1e-3,(sc.x+sc.y+sc.z)/3);const m=new THREE.Mesh(o.geometry,olMat(Math.round(ww*1000)/1000));m.userData.isOl=true;m.castShadow=false;m.receiveShadow=false;o.userData.ol=true;o.add(m);}}

// 爪を少しずつ切る断面（血管の長さは変わらない）。12/30 藤原さん「血管は基本は伸びない」
function clipper(open){const g=new THREE.Group();const st=new THREE.MeshStandardMaterial({color:0xcdd2d6,metalness:.1,roughness:.35});const hd=new THREE.MeshStandardMaterial({color:0x2f5a44,roughness:.55});
  for(const sg of [1,-1]){const h=new THREE.Group();h.rotation.x=sg*(0.05+open*0.42);
    const sh=new THREE.Shape();sh.moveTo(-.95,0);sh.quadraticCurveTo(-.7,.2,-.2,.17);sh.lineTo(.12,.12);sh.lineTo(.12,-.05);sh.lineTo(-.2,-.02);sh.quadraticCurveTo(-.6,.03,-.95,0);
    const bg=new THREE.ExtrudeGeometry(sh,{depth:.09,bevelEnabled:true,bevelSize:.012,bevelThickness:.012,bevelSegments:2});bg.translate(0,0,-.045);bg.rotateY(Math.PI/2);if(sg<0)bg.scale(1,-1,1);
    if(sg<0){const ix=bg.index;if(!ix){const p=bg.attributes.position,a=p.array;for(let i=0;i<a.length;i+=9){for(let k=0;k<3;k++){const t=a[i+3+k];a[i+3+k]=a[i+6+k];a[i+6+k]=t;}}bg.computeVertexNormals();}}
    h.add(new THREE.Mesh(bg,st));
    const c=new THREE.CatmullRomCurve3([new THREE.Vector3(0,-sg*.02,-.08),new THREE.Vector3(0,-sg*.2,-.5),new THREE.Vector3(0,-sg*.3,-1.1),new THREE.Vector3(0,-sg*.22,-1.9)]);
    h.add(new THREE.Mesh(new THREE.TubeGeometry(c,30,.095,14,false),hd));g.add(h);}
  const pv=new THREE.Mesh(new THREE.CylinderGeometry(.09,.09,.2,24),new THREE.MeshStandardMaterial({color:0xf6d77a,roughness:.4}));pv.rotation.z=Math.PI/2;g.add(pv);return g;}
export function makeCutSection(t,cuts,us){
  const g=makeToeSection({nailLen:.85,quickLen:.5});const {pts}=g.userData;const curve=new THREE.CatmullRomCurve3(pts);
  const old=g.children.find(o=>o.renderOrder===-1);const qk=g.children[g.children.length-1];qk.userData.noOutline=true;qk.material.side=THREE.DoubleSide;g.remove(old);const mat=old.material;
  let k=0;while(k<cuts.length&&t>=cuts[k])k++;const u=us[k];
  const nl=new THREE.Mesh(nailGeoRange(curve,.34,0,u),mat);nl.renderOrder=-1;g.add(nl);
  for(let i=0;i<k;i++){const dt=t-cuts[i];const o=curve.getPointAt((us[i]+us[i+1])/2);const m=new THREE.Mesh(nailGeoRange(curve,.34,us[i+1],us[i],o),new THREE.MeshStandardMaterial({color:0xb3a79b,roughness:.4,side:THREE.DoubleSide}));m.userData.noOutline=true;
    const y=Math.max(.06,o.y-4.5*dt*dt);const f=Math.min(dt,Math.sqrt(Math.max(0,o.y-.06)/4.5));m.position.set(o.x+f*.5,y,o.z+f*.15-i*.12);m.rotation.set(f*5,f*2,0);m.castShadow=true;g.add(m);}
  // 爪切り
  let ci=cuts.findIndex(c=>t<c+.16);if(ci<0)ci=cuts.length-1;const c=cuts[ci];const un=us[ci+1];const p=curve.getPointAt(un),tg=curve.getTangentAt(un);
  const sm=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x);};
  let op=t<c?1-sm((t-(c-.2))/.2):sm((t-c)/.16);
  let away=ci===0?1-sm((t-(c-.75))/.5):0;if(ci===cuts.length-1&&t>c+.12)away=sm((t-c-.12)/.55);
  let q=p.clone(),d=tg.clone();if(ci>0&&t<c){const w=sm((t-(cuts[ci-1]+.16))/.3);const p0=curve.getPointAt(us[ci]),d0=curve.getTangentAt(us[ci]);q=p0.lerp(p,w);d=d0.lerp(d,w).normalize();}
  if(away<.99){const cl=clipper(op);d.x+=.3;d.y=Math.max(d.y,-.12*d.length());d.y=-.02;d.z=Math.max(d.z,.6);d.normalize();const n=new THREE.Vector3(0,1,0);const mt=new THREE.Matrix4().lookAt(d,new THREE.Vector3(),n);
    cl.quaternion.setFromRotationMatrix(mt);cl.rotateY(Math.PI);cl.position.copy(q).addScaledVector(d,.8+away*3.2);cl.traverse(o=>{o.castShadow=true;});g.add(cl);}
  g.userData.cutTip=curve.getPointAt(u);return g;}
