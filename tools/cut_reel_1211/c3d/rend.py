import sys,json,base64,http.server,threading,functools
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8767),functools.partial(Q,directory='.'));threading.Thread(target=srv.serve_forever,daemon=True).start()
JS=r"""
async ([hl,cam,tgt,S,S2])=>{
 const X=__t.X(); const {faces,scene,camera,renderer,THREE}=X;
 const G=new THREE.Color('#8f8a99');
 faces.forEach(f=>{const m=f.material;const k=f.userData.key;const c=hl[k];m.color.copy(c?new THREE.Color(c):G);m.emissive.setHex(0);m.opacity=1;m.transparent=false;m.depthWrite=true;
   if(f.userData.edge){f.userData.edge.material.color.setHex(0x3a3640);f.userData.edge.material.opacity=c?0.35:0.22;}});
 const L=__t.X().labelG; if(L)L.visible=false;
 scene.children.forEach(o=>{if(o.type==='GridHelper'){o.material.color&&o.material.color.set? null:null; o.visible=true; o.material.opacity=.35;}});
 scene.traverse(o=>{if(o.userData&&(o.userData.red))o.visible=false;});
 scene.background=new THREE.Color('#f1ece4'); if(!window.__amb){window.__amb=new THREE.AmbientLight(0xffffff,0.12);scene.add(window.__amb);window.__low=new THREE.DirectionalLight(0xffffff,0);window.__low.position.set(1,-4,4);scene.add(window.__low);} window.__low.intensity=(S2||0);
 camera.position.set(...cam); camera.lookAt(new THREE.Vector3(...tgt)); camera.aspect=1; camera.updateProjectionMatrix();
 const old=renderer.getSize(new THREE.Vector2()); renderer.setPixelRatio(1); renderer.setSize(S,S,false);
 renderer.render(scene,camera); const u=renderer.domElement.toDataURL('image/png'); return u;}
"""
def main(jobs, S=1000):
  with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':900,'height':900})
    pg.route('**/*', lambda r: r.abort() if not r.request.url.startswith('http://127.0.0.1') else r.continue_())
    pg.goto('http://127.0.0.1:8767/b.html'); pg.wait_for_timeout(2500)
    pg.evaluate("(async()=>{await __t.switchStyle('full');})()"); pg.wait_for_timeout(1500)
    # stop render loop interference: controls update moves camera; disable
    pg.evaluate("(()=>{const X=__t.X();X.controls.enabled=false;X.controls.update=()=>{};})()")
    for jb in jobs:
      name,hl,cam,tgt=jb[:4]; low=jb[4] if len(jb)>4 else 0
      u=pg.evaluate(JS,[hl,cam,tgt,S,low])
      open(name,'wb').write(base64.b64decode(u.split(',')[1]))
    b.close()
if __name__=='__main__':
  jobs=json.load(open(sys.argv[1])); main(jobs)
  srv.shutdown()
