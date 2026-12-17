const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();let err=0;p.on('pageerror',e=>{err++;console.log('ERR',e.message)});
await p.addInitScript(()=>{window.__now=0;performance.now=()=>window.__now*1000;window.requestAnimationFrame=cb=>{window.__cb=cb;return 1;};});
await p.goto('file:///mnt/user-data/outputs/fine_family_pixel.html');
for(const sq of ['letter','argument','test']){
 await p.evaluate(n=>seqStart(n),sq);const D=await p.evaluate(()=>CIN.seq.d);const N=Math.ceil(D*30);
 const prev={};const st={};let pops=0,tele=0,maxv=0,enters=0,exits=0;const ev=[];
 for(let i=0;i<N;i++){const r=await p.evaluate(()=>{window.__now+=1/30;window.__cb();var vw=120/cam.z;return ents.map(e=>[e.id,e.x,e.hidden?1:0,(CIN?(T-CIN.t0):0),cam.x-vw,cam.x+vw]);});
  r.forEach(([id,x,h,t,vl,vr])=>{const out=v=>v<vl-10||v>vr+10;const q=prev[id];if(q){const v=Math.abs(x-q.x)*30;
    if(!h&&!q.h){ if(v>maxv&&!(t>34&&t<48)&&v<2000)maxv=v; if(v>150&&!(t>33.9&&t<48)&&!(Math.abs(t-q.t)>1)){tele++;if(tele<6)ev.push('jump '+id+' '+q.x.toFixed(0)+'->'+x.toFixed(0)+' @'+t.toFixed(1));} }
    if(q.h&&!h){ if(out(x)){enters++;ev.push('walk-in '+id+' @'+t.toFixed(1));} else {pops++;if(![0,6,17.5,25,34,50].some(c=>Math.abs(t-c)<.2))ev.push('POP-IN '+id+' x'+x.toFixed(0)+' @'+t.toFixed(1));} }
    if(!q.h&&h){ if(out(q.x)){exits++;ev.push('walk-out '+id+' @'+t.toFixed(1));} else {pops++;ev.push('POP-OUT '+id+' x'+q.x.toFixed(0)+' @'+t.toFixed(1));} }}
   prev[id]={x,h,t};});}
 console.log(sq,'walk-ins',enters,'walk-outs',exits,'pops',pops,'bigJumps',tele,'maxSpeed px/s',maxv.toFixed(0));ev.slice(0,14).forEach(e=>console.log('   ',e));}
console.log('errors',err);await b.close();})();
