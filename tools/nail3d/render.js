const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const specs=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));const outDir=process.argv[3]||'out3d';fs.mkdirSync(outDir,{recursive:true});
const srv=http.createServer((q,s)=>{const p=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));if(!fs.existsSync(p)){s.writeHead(404);return s.end();}const t={'.html':'text/html','.js':'text/javascript'}[path.extname(p)]||'application/octet-stream';s.writeHead(200,{'Content-Type':t});fs.createReadStream(p).pipe(s);}).listen(8766,async()=>{
 const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 for(const it of specs){const pg=await b.newPage({viewport:{width:1920,height:1920}});pg.on('pageerror',e=>console.log('E',it.name,e.message));
  await pg.addInitScript(sp=>{window.SPEC=sp;},it.spec);await pg.goto('http://localhost:8766/r3d.html');await pg.waitForFunction('window.__done',{timeout:180000});
  await pg.screenshot({path:path.join(outDir,it.name+'.png')});await pg.close();console.log('ok',it.name);}
 await b.close();srv.close();});
