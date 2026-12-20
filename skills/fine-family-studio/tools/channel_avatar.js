// Renders Inspector Fine's portrait from the show's pixel engine into an 800x800 channel avatar.
// usage: node channel_avatar.js [face=smug] [out.png] [scale=2.0]
const {chromium}=require('playwright');const fs=require('fs');
const FACE=process.argv[2]||'smug', OUT=process.argv[3]||'avatar.png';
(async()=>{const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>console.log('PAGEERR',e.message));
await p.goto('file://'+require('path').resolve(__dirname,'../assets/fine_family_pixel.html'));await p.waitForTimeout(800);
const url=await p.evaluate(([FACE,SC])=>{const e=mkE('ins',120,1);const P=pose(e,soloI(e),0);
 const im=drawChar(e.S,Object.assign({},P,{view:'f',face:FACES[FACE]||P.face,blink:0,lookX:0,lookY:0}));
 const sc=document.createElement('canvas');sc.width=im.w;sc.height=im.h;const id=sc.getContext('2d').createImageData(im.w,im.h);id.data.set(im.d);sc.getContext('2d').putImageData(id,0,0);
 // head bbox: top opaque row
 let top=im.h,l=im.w,r=0;for(let y=0;y<im.h;y++)for(let x=0;x<im.w;x++)if(im.d[(y*im.w+x)*4+3]>0){top=Math.min(top,y);l=Math.min(l,x);r=Math.max(r,x);}
 const N=100,c=document.createElement('canvas');c.width=c.height=N;const g=c.getContext('2d');g.imageSmoothingEnabled=false;
 g.fillStyle='#1b2238';g.fillRect(0,0,N,N);
 // watch-dial ring (Fine's power: one turn of the watch)
 const cx=50,cy=50;for(let y=0;y<N;y++)for(let x=0;x<N;x++){const d=Math.hypot(x+.5-cx,y+.5-cy);
  if(d<40)g.fillStyle=d<38?'#26304f':'#e0b24a',g.fillRect(x,y,1,1);}
 for(let k=0;k<12;k++){const a=k*Math.PI/6,R=34;g.fillStyle=k%3?'#7d6a3c':'#e0b24a';const s=k%3?1:2;g.fillRect(Math.round(cx+Math.sin(a)*R-s/2),Math.round(cy-Math.cos(a)*R-s/2),s,s);}
 // character: scale 1 sprite, head near the dial centre, body runs off the bottom
 const S=SC,dw=Math.round(im.w*S),dh=Math.round(im.h*S),dx=Math.round(cx-((l+r)/2+.5)*S),dy=Math.round(13-top*S);
 g.save();g.beginPath();g.arc(cx,cy,38,Math.PI*.98,Math.PI*.02);g.lineTo(N,N);g.lineTo(0,N);g.closePath();g.clip();g.drawImage(sc,dx,dy,dw,dh);g.restore();
 g.drawImage(sc,0,0,im.w,top+18,dx,dy,dw,Math.round((top+18)*S));   // head and hat may break out of the ring
 const o=document.createElement('canvas');o.width=o.height=800;const og=o.getContext('2d');og.imageSmoothingEnabled=false;og.drawImage(c,0,0,800,800);
 return o.toDataURL('image/png');},[FACE,+(process.argv[4]||2.0)]);
fs.writeFileSync(OUT,Buffer.from(url.split(',')[1],'base64'));console.log('wrote',OUT);await b.close();})();
