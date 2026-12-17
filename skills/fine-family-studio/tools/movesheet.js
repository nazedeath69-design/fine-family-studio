// node movesheet.js page.html out.png id moves(comma) -> rows=moves, cols=8 samples, simulated at 60fps so springs are real
const {chromium}=require('playwright');
(async()=>{const [pg,out,id,mv]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+pg);await p.waitForTimeout(400);
const url=await p.evaluate(({id,mv})=>{const names=mv.split(','),C=8,Z=4,CW=80,CH=80;const c=document.createElement('canvas');c.width=CW*Z*C;c.height=CH*Z*names.length;const x=c.getContext('2d');x.fillStyle='#c9d3de';x.fillRect(0,0,c.width,c.height);x.imageSmoothingEnabled=false;
 names.forEach((n,r)=>{const e=mkE(id,120,1);const d=MOVES[n].d,dt=1/60;let P,shot=0;for(let f=0;f<=Math.round(d*60);f++){const k=f/Math.round(d*60);T=f*dt;P=e.P=pose(e,moveP({},n,k,120,1),dt);
   if(k>=shot/(C-1)-1e-9&&shot<C){const im=drawChar(e.S,P);const t=document.createElement('canvas');t.width=im.w;t.height=im.h;const dd=t.getContext('2d').createImageData(im.w,im.h);dd.data.set(im.d);t.getContext('2d').putImageData(dd,0,0);
    const gx=shot*CW*Z+CW*Z/2+(e.x-120)*Z, gy=(r+1)*CH*Z-6*Z+e.y*Z;x.drawImage(t,gx-im.ox*Z,gy-im.oy*Z,im.w*Z,im.h*Z);x.fillStyle='#000';x.font='20px monospace';if(!shot)x.fillText(n,6,r*CH*Z+22);shot++;}}});
 return c.toDataURL();},{id,mv});require('fs').writeFileSync(out,Buffer.from(url.split(',')[1],'base64'));await b.close();})();
