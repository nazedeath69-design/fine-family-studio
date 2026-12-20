// "One Turn" Part 1 thumbnail (1920x1080): Fine and Krell face off, drawn by the pixel engine at 320x180 and scaled x6,
// over a blurred frame of the burning street from the film.
// usage: node thumbnail_one_turn.js <blurred_bg_1920x1080.png> [out.png]
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const BG='data:image/png;base64,'+fs.readFileSync(process.argv[2]).toString('base64'),OUT=process.argv[3]||'thumbnail.png';
(async()=>{const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>console.log('PAGEERR',e.message));
await p.goto('file://'+path.resolve(__dirname,'../assets/fine_family_pixel.html'));await p.waitForTimeout(800);
const url=await p.evaluate(async BG=>{
 const W=320,H=180,c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');g.imageSmoothingEnabled=false;
 const px=(col,x,y,w=1,h=1)=>{g.fillStyle=col;g.fillRect(x,y,w,h);};
 const sprite=(id,face,flip)=>{const e=mkE(id,0,1);if(SPECS[id])e.S=SPECS[id];const P=pose(e,soloI(e),0);
  const im=drawChar(e.S,Object.assign({},P,{view:'q',blink:0,lookX:0,lookY:0,face:FACES[face]}));
  const s=document.createElement('canvas');s.width=im.w;s.height=im.h;const d=s.getContext('2d').createImageData(im.w,im.h);
  for(let y=0;y<im.h;y++)for(let x=0;x<im.w;x++){const si=(y*im.w+(flip?im.w-1-x:x))*4;for(let k=0;k<4;k++)d.data[(y*im.w+x)*4+k]=im.d[si+k];}
  s.getContext('2d').putImageData(d,0,0);let t=im.h;for(let i=3;i<im.d.length;i+=4)if(im.d[i])t=Math.min(t,Math.floor(i/4/im.w));return {s,t,w:im.w};};
 // a sprite at 3x with a 1px dark outline, so it pops off the background
 const place=(sp,cx,top,k)=>{const L=document.createElement('canvas');L.width=W;L.height=H;const lg=L.getContext('2d');lg.imageSmoothingEnabled=false;
  lg.drawImage(sp.s,Math.round(cx-sp.w*k/2),Math.round(top-sp.t*k),sp.w*k,sp.s.height*k);
  const a=lg.getImageData(0,0,W,H).data,on=(x,y)=>x>=0&&y>=0&&x<W&&y<H&&a[(y*W+x)*4+3]>0;
  for(let y=0;y<H;y++)for(let x=0;x<W;x++)if(!on(x,y)&&(on(x-1,y)||on(x+1,y)||on(x,y-1)||on(x,y+1)))px('#090c16',x,y);g.drawImage(L,0,0);};
 // clash between them: purple (Krell's gauntlet) meets gold (Fine), white-hot core
 const cx=160,cy=74;let seed=3;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
 for(let r=48;r>4;r-=3){g.globalAlpha=.08;g.fillStyle=r>22?'#9b5cff':'#ffe08a';g.beginPath();g.arc(cx,cy,r,0,7);g.fill();}g.globalAlpha=1;
 for(let i=0;i<16;i++){let a=i/16*Math.PI*2+rnd()*.3,x=cx,y=cy,col=i%2?'#c79bff':'#ffd65a';for(let s=0;s<22+rnd()*18;s++){x+=Math.cos(a)*1.5;y+=Math.sin(a)*1.5;a+=(rnd()-.5)*.6;px(col,Math.round(x),Math.round(y),s<12?2:1,s<12?2:1);}}
 for(let y=-8;y<=8;y++)for(let x=-8;x<=8;x++){const d=x*x+y*y;if(d<=64)px(d<25?'#ffffff':'#fff2c2',cx+x,cy+y);}
 place(sprite('krl','evil',1),238,4,3);
 place(sprite('ins','rage',0),78,16,3);
 // title: pixel-crisp text with a thick outline
 const text=(str,size,y,fill1,fill2)=>{const t=document.createElement('canvas');t.width=W;t.height=size+16;const tg=t.getContext('2d');
  tg.font='900 '+size+'px "Inter Display", "DejaVu Sans"';tg.textAlign='center';tg.textBaseline='top';tg.fillStyle='#fff';tg.fillText(str,W/2,8);
  const d=tg.getImageData(0,0,W,t.height).data,on=(x,yy)=>x>=0&&yy>=0&&x<W&&yy<t.height&&d[(yy*W+x)*4+3]>110;
  for(let yy=0;yy<t.height;yy++)for(let x=0;x<W;x++){if(on(x,yy))continue;let o=0;for(let dy=-2;dy<=2;dy++)for(let dx=-2;dx<=2;dx++)if(dx*dx+dy*dy<=5&&on(x+dx,yy+dy))o=1;
   if(o||on(x-3,yy-3))px('#090c16',x,y+yy);}
  for(let yy=0;yy<t.height;yy++)for(let x=0;x<W;x++)if(on(x,yy))px(yy<t.height/2?fill1:fill2,x,y+yy);};
 text('ONE TURN',44,122,'#ffe066','#f2a93b');
 const o=document.createElement('canvas');o.width=1920;o.height=1080;const og=o.getContext('2d');
 const bg=new Image();bg.src=BG;await bg.decode();og.drawImage(bg,0,0,1920,1080);
 const v=og.createRadialGradient(960,540,300,960,540,1150);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(5,6,14,.75)');og.fillStyle=v;og.fillRect(0,0,1920,1080);
 og.imageSmoothingEnabled=false;og.drawImage(c,0,0,1920,1080);
 return o.toDataURL('image/png');},BG);
fs.writeFileSync(OUT,Buffer.from(url.split(',')[1],'base64'));console.log('wrote',OUT);await b.close();})();
