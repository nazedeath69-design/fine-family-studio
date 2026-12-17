// usage: node faces.js page.html out.png [view]   -> head close-ups, rows=characters, cols=moods
const {chromium}=require('playwright');
(async()=>{const [pg,out,vw]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+pg);await p.waitForTimeout(400);
const url=await p.evaluate((vw)=>{const ids=["ins","min","pip","gra","dot","bri","vil"],moods=["neutral","happy","angry","sad","surprised","scared"];const Z=7,HW=40,HH=36;
 const c=document.createElement('canvas');c.width=HW*Z*moods.length;c.height=HH*Z*ids.length;const x=c.getContext('2d');x.fillStyle='#c9d3de';x.fillRect(0,0,c.width,c.height);x.imageSmoothingEnabled=false;
 ids.forEach((id,r)=>moods.forEach((m,k)=>{const e=mkE(id,0,1);e.mood=m;let P;for(let i=0;i<4;i++)P=e.P=pose(e,{view:vw||"q",nolife:1},.016);P.blink=0;const im=drawChar(e.S,P);
  let top=0;outer:for(let yy=0;yy<im.h;yy++)for(let xx=0;xx<im.w;xx++)if(im.d[(yy*im.w+xx)*4+3]>0){top=yy;break outer;}
  const t=document.createElement('canvas');t.width=im.w;t.height=im.h;const d=t.getContext('2d').createImageData(im.w,im.h);d.data.set(im.d);t.getContext('2d').putImageData(d,0,0);
  const sx=Math.max(0,Math.round(im.w/2-HW/2));x.drawImage(t,sx,top,HW,HH,k*HW*Z,r*HH*Z,HW*Z,HH*Z);}));
 return c.toDataURL();},vw);
require('fs').writeFileSync(out,Buffer.from(url.split(',')[1],'base64'));await b.close();})();
