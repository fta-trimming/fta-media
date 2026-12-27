// node arender.js jobs.json  … jobs: [{name, spec, secs}] → frames/<name>/f%04d.jpg（30fps）
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const jobs=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));const fps=+(process.argv[3]||30);
const port=9100+Math.floor(Math.random()*200);
const srv=http.createServer((q,s)=>{const p=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));if(!fs.existsSync(p)){s.writeHead(404);return s.end();}const t={'.html':'text/html','.js':'text/javascript'}[path.extname(p)]||'application/octet-stream';s.writeHead(200,{'Content-Type':t});fs.createReadStream(p).pipe(s);}).listen(port,async()=>{
 const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>console.log('E',e.message));
 await pg.goto(`http://localhost:${port}/anim.html`);await pg.waitForFunction('window.__ready',{timeout:120000});
 for(const j of jobs){await pg.reload();await pg.waitForFunction('window.__ready',{timeout:120000});const out=path.join(__dirname,'frames',j.name);fs.mkdirSync(out,{recursive:true});const N=Math.max(2,Math.round(j.secs*fps));const t0=Date.now();
  for(let i=0;i<N;i++){const fp=path.join(out,`f${String(i).padStart(4,'0')}.jpg`);if(fs.existsSync(fp))continue;if(i%50==49){await pg.reload();await pg.waitForFunction('window.__ready',{timeout:120000});}const d=await pg.evaluate(([s,t])=>window.renderFrame(s,t),[j.spec,i/(N-1)]);fs.writeFileSync(fp,Buffer.from(d.split(',')[1],'base64'));}
  console.log('ok',j.name,N,'s/f',((Date.now()-t0)/N/1000).toFixed(2));}
 await b.close();srv.close();});
