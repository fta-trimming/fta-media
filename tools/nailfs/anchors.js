const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const req=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));const port=9400+Math.floor(Math.random()*200);
const srv=http.createServer((q,s)=>{const p=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));if(!fs.existsSync(p)){s.writeHead(404);return s.end();}const t={'.html':'text/html','.js':'text/javascript'}[path.extname(p)]||'application/octet-stream';s.writeHead(200,{'Content-Type':t});fs.createReadStream(p).pipe(s);}).listen(port,async()=>{
 const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:1080,height:1920}});await pg.goto(`http://localhost:${port}/anim.html`);await pg.waitForFunction('window.__ready');
 const out={};for(const r of req){out[r.key]=await pg.evaluate(([s,t])=>window.anchors(s,t),[r.spec,r.t]);}
 fs.writeFileSync(process.argv[3],JSON.stringify(out));await b.close();srv.close();});
