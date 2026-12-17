const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();let err=0;p.on('pageerror',e=>{err++;console.log('ERR',e.message)});
await p.addInitScript(()=>{window.__now=0;performance.now=()=>window.__now*1000;window.requestAnimationFrame=cb=>{window.__cb=cb;return 1;};});
await p.goto('file:///mnt/user-data/outputs/fine_family_pixel.html');
for(const sq of ['letter','argument','test']){
 await p.evaluate(n=>seqStart(n),sq);const D=await p.evaluate(()=>CIN.seq.d);const N=Math.ceil(D*30);
 let head=0,clip=0,feet=0,jit=0,tot=0;const by={};let px=null;
 for(let i=0;i<N;i++){const r=await p.evaluate(()=>{window.__now+=1/30;window.__cb();var vf=barsA>.5?.793:1,hw=120/cam.z,hh=67.5/cam.z,vl=cam.x-hw,vr=cam.x+hw,vt=cam.y-hh*vf,vb=cam.y+hh*vf;var h=0,c=0,f=0;
  ents.forEach(e=>{if(e.hidden||!e.img)return;var l=e.x-14,r=e.x+14,t=GY+e.y-e.img.oy+(function(im){if(im._tr!=null)return im._tr;var r=0;for(;r<im.h;r++){var any=false;for(var x=0;x<im.w;x++)if(im.d[(r*im.w+x)*4+3]>40){any=true;break;}if(any)break;}im._tr=r;return r;})(e.img),bt=GY+e.y;if(r<vl||l>vr)return;if((l<vl&&r>vl+2)||(l<vr-2&&r>vr))c=1;if(t<vt-1)h=1;if(bt>vb+.5)f=1;});
  var sh=curShot();return [h,c,f,cam.x,cam.y,cam.z,sh?sh.id:''];});
  if(r[0]||r[1]||r[2]){const k=r[6]+':'+(r[0]?'H':'')+(r[1]?'C':'')+(r[2]?'F':'');by[k]=by[k]||[];by[k].push((i/30).toFixed(1));}tot++;head+=r[0];clip+=r[1];feet+=r[2];if(px&&i>20){jit=Math.max(jit,Math.hypot(r[3]-px[0],r[4]-px[1])*30);}px=[r[3],r[4]];}
 for(const k in by)console.log('  ',k,by[k].length,'frames from',by[k][0],'to',by[k][by[k].length-1]);console.log(sq,'frames',tot,'headCut%',(100*head/tot).toFixed(0),'edgeClip%',(100*clip/tot).toFixed(0),'feetCut%',(100*feet/tot).toFixed(0),'maxCamSpeed px/s',jit.toFixed(0));}
console.log('errors',err);await b.close();})();
