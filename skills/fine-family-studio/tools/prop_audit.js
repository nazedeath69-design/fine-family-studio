const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:700}});
const er=[];p.on('pageerror',e=>er.push(e.message));
await p.goto('file:///mnt/user-data/outputs/fine_family_pixel.html');await p.waitForTimeout(800);
const locs=await p.evaluate(()=>{var m={};for(var l in LOCLAY)LOCLAY[l].forEach(function(q){(m[q[0]]=m[q[0]]||l);});return m;});
const kinds=await p.evaluate(()=>PROPLIST);
const res=[];
for(const k of kinds){
 const l=locs[k]||'park';
 await p.evaluate(([l,k])=>{loc=l;night=false;setBG();if(!items.filter(i=>i.k===k)[0]){var q=spawnItem(k,120,-2);q.z=0;q.st=1;}SPD=4;var e=mainEnt();e.hidden=false;e.x=120;e.px0=120;e.y=0;e.task=null;var it=items.filter(i=>i.k===k)[0];window._it=it;window._x0=it.x;window._zm=0;window._t0=T;startProp(e,it);window._mon=setInterval(function(){var b=items.filter(i=>i.k==='ball')[0];if(b&&Math.abs(b.x-window._it.x)<14)window._zm=Math.max(window._zm,b.z);},30);},[l,k]);
 let done=false,t=0;while(!done&&t<16000){await p.waitForTimeout(250);t+=250;done=await p.evaluate(()=>!mainEnt().task);}
 const r=await p.evaluate(()=>{clearInterval(window._mon);var e=mainEnt();return {gt:+(T-window._t0).toFixed(1),hid:!!e.hidden,x:Math.round(e.x),itx:Math.round(window._it.x),x0:Math.round(window._x0),zm:Math.round(window._zm),n:items.length,fin:!e.task};});
 res.push(k+' '+JSON.stringify(r));
}
console.log(res.join('\n'));console.log('errors',er);await b.close();})();
