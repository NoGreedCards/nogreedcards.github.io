const{chromium}=require('playwright'),fs=require('fs');const w=process.argv[2];(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()=='error'&&console.log(m.text()));await p.goto('http://localhost:8790/szene/index.html');await p.evaluate(()=>los());
const s=(n,d)=>fs.writeFileSync(n,Buffer.from(d.split(',')[1],'base64'));
if(w=='fronten'){for(const i of [0,5,7,9,6])s('f'+i+'.png',await p.evaluate(i=>front(i),i));s('back.png',await p.evaluate(()=>back()))}
else if(w.startsWith('teil_')){const k=w.slice(5);s(w+'.png',await p.evaluate(k=>{teil(k=='buehne'?k:+k);return W.r.domElement.toDataURL('image/png')},k))}
else s(w+'.png',await p.evaluate(w=>{window[w]();return W.r.domElement.toDataURL('image/png')},w));await b.close()})()
