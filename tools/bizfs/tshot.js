const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const picks=JSON.parse(process.argv[2]);const port=9500+Math.floor(Math.random()*100);
const SECS={s2:6.733,s3:9.333,s4:6.767,s5:7.233,a1:7.533,a2:8.1,a3:12.1,a4:8.933,b1:4.767,b2:6.933,b3:7.467,b4:9.567,c2:5.667,c3:7.067,c4:5.167};
const srv=http.createServer((q,s)=>{const p=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));if(!fs.existsSync(p)){s.writeHead(404);return s.end();}s.writeHead(200,{'Content-Type':p.endsWith('.html')?'text/html':'text/javascript'});fs.createReadStream(p).pipe(s);}).listen(port,async()=>{
 const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>console.log('E',e.message));pg.on('console',m=>console.log('C',m.text()));
 await pg.goto(`http://localhost:${port}/biz.html`);await pg.waitForFunction('window.__ready',{timeout:120000});fs.mkdirSync('test',{recursive:true});
 for(const [n,t] of picks){const d=await pg.evaluate(([s,t])=>window.renderFrame(s,t),[{s:n,secs:SECS[n]},t]);fs.writeFileSync(`test/${n}_${t}.jpg`,Buffer.from(d.split(',')[1],'base64'));console.log('ok',n,t);}
 await b.close();srv.close();});
