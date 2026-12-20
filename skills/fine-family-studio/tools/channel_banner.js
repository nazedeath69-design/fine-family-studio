// YouTube channel banner (2560x1440) drawn at 640x360 and scaled x4: the cast from the show's pixel engine on a night street.
// Title and cast sit inside YouTube's all-device safe area (1546x423 centred = 386x106 here).
// usage: node channel_banner.js [out.png]
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const OUT=process.argv[2]||'banner.png';
(async()=>{const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>console.log('PAGEERR',e.message));
await p.goto('file://'+path.resolve(__dirname,'../assets/fine_family_pixel.html'));await p.waitForTimeout(800);
const url=await p.evaluate(()=>{
 const W=640,H=360,GY=228,c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d');g.imageSmoothingEnabled=false;
 const R=(col,x,y,w,h)=>{g.fillStyle=col;g.fillRect(x,y,w,h);};
 let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
 // sky in flat pixel bands, stars, moon
 const sky=['#0e1426','#111a2f','#152038','#1a2642','#202d4c','#263456'];
 sky.forEach((col,i)=>R(col,0,Math.round(i*GY/sky.length),W,Math.ceil(GY/sky.length)+1));
 for(let i=0;i<90;i++){const x=Math.floor(rnd()*W),y=Math.floor(rnd()*150);R(rnd()<.2?'#e9dfb8':'#5d6a92',x,y,1,1);}
 for(let y=-11;y<=11;y++)for(let x=-11;x<=11;x++)if(x*x+y*y<=110)R(x*x+y*y>80?'#cfc4a0':'#f2e6c4',96+x,58+y,1,1);
 // far rooftops, then near houses with lit windows
 for(let x=0;x<W;){const w=24+Math.floor(rnd()*30),h=70+Math.floor(rnd()*40);R('#18203a',x,GY-h,w,h);x+=w;}
 const win=(x,y)=>R(rnd()<.55?'#e0b24a':'#3a4366',x,y,3,4);
 for(let x=-6;x<W;){const w=34+Math.floor(rnd()*22),h=38+Math.floor(rnd()*26),top=GY-h,body=['#222b48','#262f4f','#1f2843'][Math.floor(rnd()*3)];
  R(body,x,top,w,h);for(let k=0;k<=w/2+2;k++)R('#141a2e',x-2+k,top-Math.floor(k*.55),w+4-2*k,1);   // gabled roof
  for(let wy=top+6;wy<GY-12;wy+=11)for(let wx=x+5;wx<x+w-6;wx+=9)win(wx,wy);
  R('#141a2e',x+Math.floor(w/2)-3,GY-11,6,11);x+=w+2;}
 // clock tower on the right (town landmark)
 const tx=548;R('#1b2340',tx,GY-150,34,150);for(let k=0;k<20;k++)R('#141a2e',tx-3+k,GY-150-Math.floor(k*1.1),40-2*k,1);
 for(let y=-9;y<=9;y++)for(let x=-9;x<=9;x++){const d=x*x+y*y;if(d<=81)R(d>64?'#e0b24a':'#efe3c0',tx+17+x,GY-122+y,1,1);}
 R('#2b2f45',tx+17,GY-128,1,6);R('#2b2f45',tx+17,GY-122,5,1);
 // street: kerb, pavement, cobbles
 R('#3a3f58',0,GY,W,3);R('#2e3249',0,GY+3,W,12);R('#232637',0,GY+15,W,H-GY-15);
 for(let y=GY+18;y<H;y+=6)for(let x=(y/6%2)*5;x<W;x+=10)R('#2a2e42',x,y,8,4);
 [150,490].forEach(lx=>{R('#11151f',lx,GY-46,2,46);R('#e8c46a',lx-3,GY-50,8,5);for(let r=4;r<=10;r+=3){g.globalAlpha=.09;g.beginPath();g.arc(lx+1,GY-48,r,0,7);g.fillStyle='#e8c46a';g.fill();}g.globalAlpha=1;});
 // cast, front view, feet on the kerb line
 const cast=[['dot'],['gra'],['ins','smug'],['pip'],['min'],['bri']];
 cast.forEach(([id,face],i)=>{const e=mkE(id,0,1);const P=pose(e,soloI(e),0);
  const im=drawChar(e.S,Object.assign({},P,{view:'f',blink:0,lookX:0,lookY:0},face?{face:FACES[face]}:{}));
  const sc=document.createElement('canvas');sc.width=im.w;sc.height=im.h;const id2=sc.getContext('2d').createImageData(im.w,im.h);id2.data.set(im.d);sc.getContext('2d').putImageData(id2,0,0);
  const cx=Math.round(320+(i-2.5)*38);g.globalAlpha=.45;R('#070a14',cx-12,GY+1,24,2);g.globalAlpha=1;g.drawImage(sc,cx-im.ox,GY+2-im.oy);});
 // title: crisp pixel text (alpha thresholded), dark outline and drop shadow
 const t=document.createElement('canvas');t.width=W;t.height=40;const tg=t.getContext('2d');tg.font='900 22px "Inter Display", "DejaVu Sans"';tg.textAlign='center';tg.textBaseline='top';tg.fillStyle='#fff';tg.fillText('THE FINE FAMILY',W/2,6);
 const td=tg.getImageData(0,0,W,40).data,on=(x,y)=>x>=0&&y>=0&&x<W&&y<40&&td[(y*W+x)*4+3]>110,Y0=124;
 for(let y=0;y<40;y++)for(let x=0;x<W;x++){if(on(x,y))continue;let o=0;for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++)if(on(x+dx,y+dy))o=1;
  if(o)R('#0b0f1c',x,Y0+y,1,1);else if(on(x-2,y-2))R('#0b0f1c',x,Y0+y,1,1);}
 for(let y=0;y<40;y++)for(let x=0;x<W;x++)if(on(x,y))R(y<20?'#f0c860':'#d9a33e',x,Y0+y,1,1);
 const o=document.createElement('canvas');o.width=2560;o.height=1440;const og=o.getContext('2d');og.imageSmoothingEnabled=false;og.drawImage(c,0,0,2560,1440);
 return o.toDataURL('image/png');});
fs.writeFileSync(OUT,Buffer.from(url.split(',')[1],'base64'));console.log('wrote',OUT);await b.close();})();
