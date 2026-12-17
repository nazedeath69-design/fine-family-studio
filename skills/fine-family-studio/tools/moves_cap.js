// ONLY="PICK UP,THROW" renders just the segments whose label starts with those words.
// Moveset demo: node moves_cap.js [outdir]  -> frames + moves.json (labels)
const {chromium}=require('playwright');const fs=require('fs');const PAGE='file://'+(process.env.FF_PAGE||require('path').resolve(__dirname,'../assets/fine_family_pixel.html'));const DIR=process.argv[2]||'mframes';fs.mkdirSync(DIR,{recursive:true});
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:900}});
p.on('pageerror',e=>console.log('PAGEERR',e.message));
await p.addInitScript(()=>{window.__now=0;performance.now=()=>window.__now*1000;window.__cb=null;window.requestAnimationFrame=cb=>{window.__cb=cb;return 1;};Math.random=(function(){let s=7;return function(){s=(s*1664525+1013904223)%4294967296;return s/4294967296;};})();});
await p.goto(PAGE);await p.waitForTimeout(500);
const total=await p.evaluate((ONLY)=>{
 const H=[44,114,184],ids=['pip','ins','bri'];mode='line';CIN=null;ents=ids.map((id,i)=>{const e=mkE(id,H[i],1);e.px0=H[i];e.mood='neutral';return e;});
 const SEG=[];const loc2=(l,d,f)=>SEG.push({l,d,f});
 loc2('WALK RIGHT',1.7,(e,t,i)=>({mvx:26}));loc2('WALK LEFT',1.7,(e,t,i)=>({mvx:-26}));
 loc2('WALK DOWN (toward camera)',1.1,()=>({mvy:15}));loc2('WALK UP (away)',1.1,()=>({mvy:-15}));
 loc2('RUN RIGHT',.85,()=>({mvx:60,run:1}));loc2('RUN LEFT',.85,()=>({mvx:-60,run:1}));
 loc2('',.6,(e,t,i)=>({x:H[i],kp:6,dir:1}));
 ['jump','punch','cross','uppercut','haymaker','kick','highkick','spin','spinkick','swing','crouch','dodge','hurt'].forEach(n=>{const d=MOVES[n].d,gap=.45;
  loc2(n.toUpperCase(),2*(d+gap),(e,t,i)=>{const c=t%(d+gap);return c<d?moveP({},n,c/d,H[i],1):Object.assign(moveP({},n,1,H[i],1),{});});});
 const one=(n,hold)=>{const d=MOVES[n].d;loc2(n==='getup'?'GET UP':n.toUpperCase(),d+(hold||.5),(e,t,i)=>moveP({},n,Math.min(1,t/d),H[i],1));};
 loc2('BLOCK',MOVES.block.d+.5,(e,t,i)=>moveP({},'block',Math.min(1,t/MOVES.block.d),H[i],1));
 one('fall',.6);one('getup',.4);loc2('',.7,(e,t,i)=>({x:H[i],kp:5,dir:1}));
 const cd=MOVES.climb.d,CN=2;loc2('CLIMB (ladder)',2*CN*cd+.4,(e,t,i)=>{let tt=t<CN*cd?t:(t<CN*cd+.4?CN*cd:2*CN*cd+.4-t);tt=Math.max(0,tt);const n=Math.min(CN-1,Math.floor(tt/cd)),k=tt>=CN*cd?1:(tt-n*cd)/cd;const I=moveP({},'climb',k,H[i],1);I.hop=(I.hop||0)+n*14;I.ladder=1;return I;});
 one('victory',.6);one('victory',.6);
 const mv=(n,k,x,dir)=>moveP({},n,k,x,dir);
 loc2('CARRY (walk right)',1.8,(e,t,i)=>mv('carry',Math.min(1,t/.45),H[i]+Math.max(0,t-.45)*20,1));
 loc2('CARRY (walk left)',1.4,(e,t,i)=>mv('carry',1,H[i]+27-t*19,-1));
 loc2('PUSH',2.2,(e,t,i)=>{const x=H[i]+Math.max(0,t-.5)*12;const I=mv('push',Math.min(1,t/.5),x,1);I.prop={k:'crate',x:x+17+[0,3,5][i],y:-1};return I;});
 loc2('PULL',2.2,(e,t,i)=>{const x=H[i]+20-Math.max(0,t-.5)*12;const I=mv('pull',Math.min(1,t/.5),x,1);I.prop={k:'crate',x:x+16+[0,3,5][i],y:-1};return I;});
 loc2('',.5,(e,t,i)=>({x:H[i],kp:6,dir:1}));
 loc2('CRAWL',2.7,(e,t,i)=>mv('crawl',(t/MOVES.crawl.d)%1,H[i]+t*9,1));
 loc2('',.9,(e,t,i)=>({x:H[i],kp:5,dir:1}));
 loc2('PICK UP',MOVES.pickup.d+.4,(e,t,i)=>{const k=Math.min(1,t/MOVES.pickup.d),I=mv('pickup',k,H[i],1);if(k<.36)I.prop={k:'parcel',x:H[i]+13,y:1};return I;});
loc2('THROW',MOVES.throw.d+.9,(e,t,i)=>{const d=MOVES.throw.d,k=Math.min(1,t/d),I=mv('throw',k,H[i],1);const tl=(90+Math.sqrt(8100+4*260*24))/520,tr=Math.min(t-.55*d,tl);if(tr>0)I.prop={k:'parcel',x:H[i]+12+70*tr,y:1,z:Math.max(0,24+90*tr-260*tr*tr)};return I;});
loc2('OPEN DOOR',MOVES.opendoor.d+.5,(e,t,i)=>{const k=Math.min(1,t/MOVES.opendoor.d),I=mv('opendoor',k,H[i]-8,1);I.prop={k:k<.45?'door':'dooropen',x:H[i]+8,y:-3};return I;});
loc2('DIVE',MOVES.dive.d+.4,(e,t,i)=>mv('dive',Math.min(1,t/MOVES.dive.d),H[i]-18,1));
loc2('ROLL',MOVES.roll.d+.4,(e,t,i)=>mv('roll',Math.min(1,t/MOVES.roll.d),H[i]-14,1));
loc2('TACKLE',MOVES.tackle.d+.4,(e,t,i)=>mv('tackle',Math.min(1,t/MOVES.tackle.d),H[i]-12,1));
loc2('FLYING KICK',MOVES.flykick.d+.4,(e,t,i)=>mv('flykick',Math.min(1,t/MOVES.flykick.d),H[i]-12,1));
loc2('SWEEP',MOVES.sweep.d+.4,(e,t,i)=>mv('sweep',Math.min(1,t/MOVES.sweep.d),H[i],1));
loc2('KNEE',MOVES.knee.d+.4,(e,t,i)=>mv('knee',Math.min(1,t/MOVES.knee.d),H[i],1));
loc2('ELBOW',MOVES.elbow.d+.4,(e,t,i)=>mv('elbow',Math.min(1,t/MOVES.elbow.d),H[i],1));
loc2('HEADBUTT',MOVES.headbutt.d+.4,(e,t,i)=>mv('headbutt',Math.min(1,t/MOVES.headbutt.d),H[i],1));
loc2('BACKFLIP',MOVES.backflip.d+.4,(e,t,i)=>mv('backflip',Math.min(1,t/MOVES.backflip.d),H[i]+9,1));
loc2('SLIDE',MOVES.slide.d+.4,(e,t,i)=>mv('slide',Math.min(1,t/MOVES.slide.d),H[i]-16,1));
loc2('SIT (bench)',MOVES.sit.d+.3,(e,t,i)=>{const I=mv('sit',Math.min(1,t/MOVES.sit.d),H[i],1);I.prop={k:'bench',x:H[i]+9,y:-3};return I;});
 if(ONLY)SEG.splice(0,SEG.length,...SEG.filter(q=>ONLY.split(',').some(w=>q.l.startsWith(w))));let acc=0;SEG.forEach(s=>{s.t0=acc;acc+=s.d;});window.MSEG=SEG;
 window.MOVEI=function(e){const i=ents.indexOf(e),tt=T-window.MT0;const s=SEG.find(q=>tt>=q.t0&&tt<q.t0+q.d)||SEG[SEG.length-1];const I=s.f(e,tt-s.t0,i);if(I.ladder){I.prop={k:'ladder',x:H[i],y:-2};}delete I.ladder;window.PI=window.PI||{};const pr=I.prop;delete I.prop;const key=i;const cur=window.PI[key];if(pr){if(!cur||cur.k!==pr.k){if(cur)items=items.filter(q=>q!==cur);const it=spawnItem(pr.k,pr.x,pr.y);it.z=0;it.vz=0;window.PI[key]=it;}const it=window.PI[key];it.x=pr.x;it.y=pr.y;it.z=pr.z||0;it.vz=0;}else if(cur){items=items.filter(q=>q!==cur);delete window.PI[key];}if(I.x==null&&!I.mvx&&!I.mvy)I.x=e.x;I.nolife=1;I.nogest=1;return I;};
 window.MT0=T;window.OUT=document.createElement('canvas');OUT.width=960;OUT.height=540;return acc;},process.env.ONLY||'');
const N=Math.round(total*30),labels=[];
for(let f=0;f<N;f++){const url=await p.evaluate(()=>{window.__now+=1/30;window.__cb&&window.__cb();const c=OUT.getContext('2d');c.imageSmoothingEnabled=false;c.drawImage(cv,0,0,960,540);
  const tt=T-MT0,s=MSEG.find(q=>tt>=q.t0&&tt<q.t0+q.d);if(s&&s.l){c.font='bold 30px monospace';c.textAlign='center';c.lineWidth=7;c.strokeStyle='#000';c.strokeText(s.l,480,48);c.fillStyle='#ffd166';c.fillText(s.l,480,48);}
  return OUT.toDataURL('image/jpeg',.92).split(',')[1];});
 fs.writeFileSync(`${DIR}/f${String(f).padStart(5,'0')}.jpg`,Buffer.from(url,'base64'));}
console.log('frames',N,'dur',total.toFixed(1));await b.close();})();
