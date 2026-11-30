const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const [f,h,o] of [['story.html',1920,'story.png'],['threads.html',1420,'threads.png']]){
const p=await b.newPage({viewport:{width:1080,height:h},deviceScaleFactor:2});await p.goto('file://'+__dirname+'/'+f);await p.waitForTimeout(800);await p.screenshot({path:o});}
await b.close();})();
