import json,sys
from playwright.sync_api import sync_playwright
h=open('block.html').read()
h=h.replace('https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js','three/node_modules/three/build/three.min.js').replace('https://cdn.jsdelivr.net/npm/three@0.128.0/','three/node_modules/three/')
h=h.replace('window.__t={','window.__ev=s=>eval(s);window.__t={',1)
assert 'CIRC(attIdx(g))+A.name' in h; h=h.replace('CIRC(attIdx(g))+A.name','A.name')
open('b2.html','w').write(h)
full=json.load(open('full.json'))
FIRM,FLOW,OFF='#d9730d','#f7cfa0','#5a5f68'
def mk(pre,rule,mmU,mmL):
    f=json.loads(json.dumps(full)); f['atts']=[];f['half']=False;f['lmShow']={k:False for k in f['lmShow']}
    ids={}
    def at(mm,how,col):
        k=f'{mm}{how}'
        if k not in ids: ids[k]=k; f['atts'].append({'id':k,'name':mm,'how':how,'color':col,'dir':'down','note':''})
        return k
    f['att']={};f['split']={};f['adir']={}
    for r in range(9):
        for s in range(8):
            v=rule(r,s)
            if v: f['att'][f'{pre}b{r}_{s}']=at(v[1],v[0],FIRM if v[0]=='firm' else FLOW)
    return f
# s:0=前 1,2=前外・外 3=後ろ外 4=後ろ  7,6,5=内側
KNEE=2
def allr(r,s):
    if r<KNEE: return ('firm','10mm')
    return ('flow','16mm') if s in(0,1,7) else ('firm','16mm')
def rear(r,s): return ('firm','16mm') if r>=KNEE and s in(3,4,5) else None
def front(r,s): return ('flow','16mm') if r>=KNEE and s in(0,1,7) else None
def ffront(r,s): return ('flow','13mm') if s in(0,1,7) else None

# 写真の向きに合わせる：後肢の写真は前が右→左足(HL)を外側から。前肢の写真は前が左→右足(FR)を外側から
J=[('d_all','HL:',allr,(1,.12,.12)),('d_rear','HL:',rear,(1,.18,-.62)),('d_front','HL:',front,(1,.18,.62)),('d_ffront','FR:',ffront,(1,.18,.62))]
JS="""([pre,cam])=>__ev(`(()=>{
 const pre='${pre}',cam=${JSON.stringify(cam)},sg=pre[1]==='L'?-1:1;
 redOn=false;refresh();head.updateMatrixWorld(true);let b=new THREE.Box3();
 const my=faces.filter(f=>f.userData.key.startsWith(pre));
 const W=p=>head.localToWorld(p.clone());
 my.forEach(f=>f.userData.pts.forEach(p=>b.expandByPoint(W(p))));
 const c=b.getCenter(new THREE.Vector3()),h=b.getSize(new THREE.Vector3());
 faces.forEach(f=>{const v=f.userData.key.startsWith(pre);f.visible=v;if(f.userData.edge)f.userData.edge.visible=v;});
 if(labelG)labelG.children.forEach(o=>{const q=o.position; if(q.lengthSq()<1e-9){return;} const w=W(q);o.visible=b.clone().expandByScalar(.06).containsPoint(w);});
 tween=null;controls.enableDamping=false;userMoved=true;
 renderer.setPixelRatio(2);renderer.setSize(1000,1250);camera.aspect=.8;camera.fov=26;camera.updateProjectionMatrix();
 const d=new THREE.Vector3(cam[0]*sg,cam[1],cam[2]).normalize();
 controls.target.copy(c);camera.position.copy(c).addScaledVector(d,h.y*3.0);camera.lookAt(c);camera.updateMatrixWorld(true);
 renderer.render(scene,camera);
 const vs=ss=>{const o=[];my.forEach(f=>{const m=f.userData.key.match(/b([0-9])_([0-9])/);if(m&&ss.includes(+m[2]))f.userData.pts.forEach(p=>o.push(W(p)));});return o;};
 const near=(ss,y,axis,mx)=>{let L=vs(ss).sort((a,b)=>Math.abs(a.y-y)-Math.abs(b.y-y)).slice(0,4);const p=new THREE.Vector3();L.forEach(q=>p.add(q));p.multiplyScalar(1/L.length);return p;};
 const Y=t=>b.max.y-h.y*t;const P=pre[0]==='H'?{'膝':near([0],Y(.42)),'飛節':near([4],Y(.65)),'足先':near([0],Y(.93))}:{'肘':near([4],Y(.38)),'手根球':near([4],Y(.8)),'足先':near([0],Y(.93))};
 const o={};Object.keys(P).forEach(k=>{const q=P[k].clone().project(camera);o[k]=[(q.x+1)*50,(1-q.y)*50];});
 return JSON.stringify({o,img:renderer.domElement.toDataURL('image/png'),n:labelG?labelG.children.length:0,lab:labelG.children.map(q=>q.type+[q.position.x,q.position.y,q.position.z].map(v=>v.toFixed(2)).join(',')).slice(0,12)});
})()`)"""
import base64
LM={}
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--allow-file-access-from-files'])
    for n,pre,rule,cam in J:
        c=b.new_context(viewport={'width':1100,'height':1300});pg=c.new_page()
        pg.on('pageerror',lambda e:print('ERR',e)); pg.route('**fonts.g*/**',lambda r:r.abort())
        pg.goto('file://'+__import__('os').getcwd()+'/b2.html')
        pg.evaluate("d=>localStorage.setItem('cut3d_full',JSON.stringify(d))",mk(pre,rule,0,0))
        pg.reload();pg.wait_for_timeout(1200)
        pg.evaluate("id=>__t.switchStyle(id)",'leg' if pre[0]=='H' else 'fore');pg.evaluate("__t.setMode('att')");pg.wait_for_timeout(1200)
        r=json.loads(pg.evaluate(JS,[pre,list(cam)]))
        open(f'c/{n}.png','wb').write(base64.b64decode(r['img'].split(',')[1]));LM[n]=r['o'];print(n,r['o'],r['n'],r['lab'][:6])
        c.close()
json.dump(LM,open('lm.json','w'))
