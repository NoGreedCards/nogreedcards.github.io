/* ===== Spieltisch der Turnierseite: zwei Spielmatten, aufgebautes Match, die aktiven Karten stehen auf ===== */
const matte=(g,z,dreh,c1,c2,c3,seed)=>flaeche(g,8.4,3.5,0,.012,z,(q,a,b)=>{const p=14,r=rng(seed),v=q.createLinearGradient(0,0,0,b);v.addColorStop(0,c1);v.addColorStop(1,c2);q.fillStyle=v;q.fillRect(0,0,a,b);
  for(let i=0;i<60;i++){q.fillStyle=`rgba(255,255,255,${.25+.5*r()})`;q.fillRect((r()*a/p|0)*p,(r()*b*.5/p|0)*p,p*.5,p*.5)}
  for(let l=0;l<3;l++){q.fillStyle=c3[l];let m=.5+.14*l;for(let i=0;i<=a/p;i++){m+=(r()-.5)*.06;m=Math.max(.42+.13*l,Math.min(.62+.13*l,m));const y=Math.floor(b*m/p)*p;q.fillRect(i*p,y,p+.5,b-y)}}
  q.strokeStyle='#fff';q.lineWidth=14;q.strokeRect(20,20,a-40,b-40);
 },{d:170,matt:1});
const wuerfel=(g,x,z,s,ry,f,n)=>{const o=new T3.Group();bx(o,s,s,s,0,s/2,0,std(f,{roughness:.35}));const P={1:[[0,0]],2:[[-1,-1],[1,1]],3:[[-1,-1],[0,0],[1,1]],5:[[-1,-1],[1,-1],[0,0],[-1,1],[1,1]],6:[[-1,-1],[1,-1],[-1,0],[1,0],[-1,1],[1,1]]};
 P[n].forEach(([a,b])=>bx(o,s*.17,.012,s*.17,a*s*.26,s,b*s*.26,leuchtMat(0xffffff)));P[3].forEach(([a,b])=>bx(o,s*.17,s*.17,.012,a*s*.26,s/2+b*s*.26,s/2,leuchtMat(0xffffff)));o.position.set(x,0,z);o.rotation.y=ry;g.add(o)};
B.tisch={w:2000,h:1040,fov:25.5,cam:[-1.1,7.4,17.2,0,.62,.2],env:.5,key:1.0,bau(R){
 const g=new T3.Group();R.add(g);
 // Platte mit Leuchtkante
 bx(g,11.6,.34,8.3,0,-.18,0,std(0x1a1244,{roughness:.55}));bx(g,11.9,.16,8.6,0,-.42,0,std(0x0b0628));tube(g,11.62,.07,0,-.2,4.17,HELL,.03);[-1,1].forEach(s=>{const t=tube(g,8.3,.07,s*5.82,-.2,0,HELL,.03);t.rotation.y=PI/2});
 const A=matte(g,2.02,0,'#0d4a40','#3aae8c',['#2a8f72','#17695a','#0a3b36'],11);A.rotation.x=-PI/2;const M2=matte(g,-2.02,0,'#20145e','#6d5be0',['#5a48c8','#38299a','#1e1560'],23);M2.rotation.set(-PI/2,0,PI);
 // je Seite: Bank, Preiskarten, Deck, Ablage; Seite 2 gespiegelt
 [[1,[0,5,7,3,6]],[-1,[3,7,0,5,0]]].forEach(([s,bank],k)=>{const ry=s>0?0:PI,L=(x,z,f,dr=0,y=.03)=>karte(g,f,x*s,y,z*s,-PI/2,0,ry+dr,.82);
  bank.forEach((f,i)=>L(-1.98+i*.98,3.02,f,[.03,-.02,.015,-.03,.02][i]));
  for(let i=0;i<6;i++){const c=karte(g,0,(-3.62+(i%2)*.24)*s,.03+.02*(i>>1),(1.02+(i>>1)*.86)*s,PI/2,0,ry,.7);}
  const n=k?26:30;for(let i=0;i<n;i++)karte(g,0,3.55*s,.03+i*.019,1.12*s,PI/2,0,ry+(i*7%5-2)*.012,.82);
  for(let i=0;i<9;i++)L(3.55,2.72,[0,3,5,0,3,0,7,3,k?0:5][i],(i*5%7-3)*.03,.03+i*.02)});
 // die beiden aktiven Karten stehen sich gegenüber
 karte(g,7,-.95,1.27,.95,-.05,.3,.05,1.72);karte(g,9,1.25,1.27,-1.0,-.05,-.24,-.04,1.72);
 [[-.95,.95,0x7de0c0],[1.25,-1.0,0xb9a6ff]].forEach(([x,z,c])=>{const r=new T3.Group();[[1.7,.08,0,-.62],[1.7,.08,0,.62]].forEach(([w,d,a,b])=>bx(r,w,.03,d,a,.03,b,leuchtMat(c)));[[-.85],[.85]].forEach(([a])=>bx(r,.08,.03,1.32,a,.03,0,leuchtMat(c)));r.position.set(x,0,z);g.add(r)});
 // Schadensmarker, Würfel, Münze
 wuerfel(g,.55,1.55,.32,.4,0xe2603f,5);wuerfel(g,1.0,1.95,.32,-.25,0xf2b52b,3);wuerfel(g,-.5,-1.75,.32,.2,0xe2603f,2);wuerfel(g,4.75,3.3,.46,.35,0x1b8f74,6);
 const mz=new T3.Mesh(new T3.CylinderGeometry(.36,.36,.07,40),std(0xf2c84b,{metalness:.7,roughness:.3}));mz.position.set(-4.85,.04,3.0);mz.castShadow=true;g.add(mz);
 funken(g,46,5,[-4.5,4.5],[.6,3.4],[-3,2.4]);
 licht(g,0xffffff,26,-3,5.5,5,14);licht(g,0x5fd0a6,24,5,3,4,11);licht(g,0x7a8bff,16,-4.5,4,-4,12)}};
