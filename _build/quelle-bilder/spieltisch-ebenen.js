// node foto.js front,theke,ecke [supersampling=2]  →  bau/<name>.png
const {chromium}=require('playwright');const fs=require('fs'),path=require('path'),http=require('http');
(async()=>{const R=path.resolve(__dirname,'..'),A=__dirname+'/bau';fs.mkdirSync(A,{recursive:true});const MT={'.html':'text/html','.js':'text/javascript','.woff2':'font/woff2','.css':'text/css','.png':'image/png','.jpg':'image/jpeg'};
const S=http.createServer((q,r)=>fs.readFile(path.join(R,decodeURIComponent(q.url.split('?')[0])),(e,b)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'Content-Type':MT[path.extname(q.url)]||'application/octet-stream'});r.end(b)}));await new Promise(o=>S.listen(0,'127.0.0.1',o));
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage();p.on('pageerror',e=>console.log('FEHLER',e.message));p.on('console',m=>{if(m.type()==='error')console.log(m.text().slice(0,300))});await p.goto(`http://127.0.0.1:${S.address().port}/laden/index.html`);const o=await p.evaluate(()=>ebenen());for(const n in o){fs.writeFileSync(`${A}/e_${n}.png`,Buffer.from(o[n].d.split(',')[1],'base64'));delete o[n].d;console.log(n,JSON.stringify(o[n]))}
await b.close();S.close()})();
