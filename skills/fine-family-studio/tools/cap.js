const {chromium}=require('playwright');const fs=require('fs');const PAGE='file://'+(process.env.FF_PAGE||require('path').resolve(__dirname,'../assets/fine_family_pixel.html'));
// NOCAP=1: no burned captions or end card (clean frames for the Shorts cut). DIR=frame folder (default frames)
const NOCAP=process.env.NOCAP==='1',DIR=process.env.DIR||'frames';fs.mkdirSync(DIR,{recursive:true});
(async()=>{
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:900}});
p.on('pageerror',e=>console.log('PAGEERR',e.message));p.on('console',m=>{if(m.type()==='error')console.log('CONERR',m.text())});
await p.addInitScript(()=>{window.__now=0;performance.now=()=>window.__now*1000;window.__cb=null;window.requestAnimationFrame=cb=>{window.__cb=cb;return 1;};Math.random=(function(){let s=12345;return function(){s=(s*1664525+1013904223)%4294967296;return s/4294967296;};})();});
await p.goto(PAGE);await p.waitForTimeout(500);
await p.evaluate(()=>{seqStart("test");});
// overlay code
await p.evaluate((NOCAP)=>{
 window.NOCAP=NOCAP;window.OUT=document.createElement('canvas');OUT.width=960;OUT.height=540;
 const COL={ins:'#9fb0ff',min:'#7fd6a0',pip:'#ffd166',gra:'#d0b08a',dot:'#7fa3d6',bri:'#ffa04a',vil:'#ff5a72',tou:'#5fe0e0',gua:'#c0c6d8',che:'#ffffff'};
 const NM={ins:'INSPECTOR FINE',min:'MINA',pip:'PIP',gra:'GRAMPS OTTO',dot:'DOT',bri:'BRICK',vil:'WARDEN TOCK',tou:'TOURIST',gua:'GUARD',che:'CHEF'};
 window.overlay=function(s,ev){const c=OUT.getContext('2d');c.imageSmoothingEnabled=false;c.drawImage(cv,0,0,960,540);
  function txt(t,x,y,sz,col,al){c.font='bold '+sz+'px monospace';c.textAlign=al||'center';c.lineWidth=sz/4;c.strokeStyle='#000';c.strokeText(t,x,y);c.fillStyle=col;c.fillText(t,x,y);}
  // shockwave rings and impact bursts
  const wxy=()=>{const a=ents.find(e=>e.id==='ins'),v=ents.find(e=>e.id==='vil');const wx=(a.x+v.x)/2+ (s>46?12:0),wy=GY-28;return [((wx-cam.x)*cam.z+120)*4,((wy-cam.y)*cam.z+67.5)*4];};
  if(s>=46.05&&s<47){const k=(s-46.05)/.9,[x,y]=wxy();for(let i=0;i<2;i++){const kk=Math.max(0,k-i*.15);if(kk<=0)continue;c.strokeStyle='rgba(255,255,255,'+(1-kk)*.8+')';c.lineWidth=6*(1-kk)+1.5;c.beginPath();c.ellipse(x,y,24+kk*190,(24+kk*190)*.55,0,0,7);c.stroke();}}
  ev.forEach(e=>{const d=s-e.s;if(d>=0&&d<.16&&(e.k==='clash'||e.k==='hit'||e.k==='block')){const [x,y]=wxy();c.strokeStyle='rgba(255,240,200,'+(1-d/.16)+')';c.lineWidth=5;for(let i=0;i<12;i++){const a=i/12*6.283,r1=14+d*200,r2=r1+36;c.beginPath();c.moveTo(x+Math.cos(a)*r1,y+Math.sin(a)*r1);c.lineTo(x+Math.cos(a)*r2,y+Math.sin(a)*r2);c.stroke();}}});
  // cards
  if(!NOCAP&&s>=55&&s<58.7){const a=Math.min(1,(s-55)/.9);c.fillStyle='rgba(8,10,20,'+a+')';c.fillRect(0,0,960,540);if(s>=55.9){txt('TO BE CONTINUED',480,250,46,'#ffffff');txt('THE FINE FAMILY  PART 2: THE LAST BELL',480,310,22,'#ffd166');txt('Pip is gone. Midnight is coming.',480,350,18,'#9fb0ff');}}
  // captions
  const L=NOCAP?null:TL.LINES.find(l=>s>=l[0]&&s<=l[1]);if(L){const id=L[2]==='mina'?'min':L[2];txt(NM[id],480,474,22,COL[id]);txt(L[3],480,508,26,'#ffffff');}
  return OUT.toDataURL('image/jpeg',.9).split(',')[1];};
 // on-screen x (0-960) of every visible character, for speaker-aware vertical crops
 window.posNow=function(){const o={};ents.forEach(e=>{if(!e.hidden)o[e.id]=Math.round(((e.x-cam.x)*cam.z+120)*4);});return o;};
},NOCAP);
const FREEZE={clash:2,hit:5,block:3,boom:6,flurry:0};
let frame=0,seen=0;const map=[],pos=[];const FPS=30;
for(;;){
 const r=await p.evaluate(({fr,fps})=>{window.__now+=1/fps;window.__cb&&window.__cb();return {s:T-CIN.t0,n:TEST_LOG.length,log:TEST_LOG.slice()};},{fr:frame,fps:FPS});
 map.push([frame/FPS,r.s]);pos.push(await p.evaluate(()=>posNow()));
 let freezeN=0;for(;seen<r.n;seen++){const k=r.log[seen].k;freezeN=Math.max(freezeN,FREEZE[k]||0);r.log[seen].v=frame/FPS;}
 const img=await p.evaluate(({s,log})=>overlay(s,log),{s:r.s,log:r.log});
 fs.writeFileSync(`${DIR}/f${String(frame).padStart(5,'0')}.jpg`,Buffer.from(img,'base64'));frame++;
 // hit-stop: hold the simulation, re-render with jitter
 for(let i=0;i<freezeN;i++){const rr=await p.evaluate(()=>{window.__cb&&window.__cb();return {s:T-CIN.t0,log:TEST_LOG.slice()};});map.push([frame/FPS,rr.s]);pos.push(await p.evaluate(()=>posNow()));const im=await p.evaluate(({s,log})=>overlay(s,log),{s:rr.s,log:rr.log});fs.writeFileSync(`${DIR}/f${String(frame).padStart(5,'0')}.jpg`,Buffer.from(im,'base64'));frame++;}
 if(r.s>=58.5||frame>2400)break;
}
const log=await p.evaluate(()=>TEST_LOG);
// recompute video times for events from map
log.forEach(e=>{let v=0;for(const m of map){if(m[1]>=e.s){v=m[0];break;}}e.v=v;});
const lines=await p.evaluate(()=>TL.LINES);
const scenes=await p.evaluate(()=>((SEQ.test&&SEQ.test.scenes)||[]).map(c=>c.t));
fs.writeFileSync(DIR==='frames'?'map.json':DIR+'.map.json',JSON.stringify({map,log,frames:frame,pos,lines,scenes}));
console.log('frames',frame,'dur',frame/FPS);
await b.close();})();
