// 1v1 fight: node fight_cap.js outdir -> frames + fight_events.json (output-time events for audio)
const {chromium}=require('playwright');const fs=require('fs');const PAGE='file://'+(process.env.FF_PAGE||require('path').resolve(__dirname,'../assets/fine_family_pixel.html'));const DIR=process.argv[2]||'fframes';fs.mkdirSync(DIR,{recursive:true});
const INIT=()=>{window.__now=0;performance.now=()=>window.__now*1000;window.__cb=null;window.requestAnimationFrame=cb=>{window.__cb=cb;return 1;};Math.random=(function(){let s=99;return function(){s=(s*1664525+1013904223)%4294967296;return s/4294967296;};})();};
async function newPage(b){const p=await b.newPage({viewport:{width:1000,height:900}});p.on('pageerror',e=>console.log('PAGEERR',e.message));await p.addInitScript(INIT);await p.goto(PAGE);await p.waitForTimeout(500);return p;}
const DUR=(900-(2*2+1*3+5*5+3*9))/30; // 900 out frames minus hit-stop (2 blocks, 1 light, 5 medium, 3 heavy hits)
async function setup(p,ADJ){await p.evaluate(([ADJ,DUR_])=>{window.ADJ=ADJ;window.DUR=DUR_;
 mode='line';CIN=null;MOODS.angry=Object.assign({},MOODS.angry,{emote:null});const A=mkE('ins',92,1),V=mkE('vil',180,-1);ents=[A,V];A.mood='angry';V.mood='angry';
 // schedule: [t,'m',move,x0,dir] | [t,'go',x,dir,run] | [t,'guard',x,dir] | [t,'idle',x,dir]
 const S={ins:[[0,'guard',92,1],[1.08,'m','block',92,1],[1.9,'go',86,1],[2.37,'m','dodge',86,1],[3.3,'guard',86,1],[3.55,'m','crouch',86,1],[4.35,'m','uppercut',86,1],[5.3,'go',100,1],
   [5.9,'m','punch',100,1],[6.6,'m','cross',100,1],[7.4,'go',110,1],[7.8,'m','kick',110,1],[8.8,'go',118,1],[9.3,'m','highkick',118,1],[10.15,'guard',118,1],
   [11.0,'m','hurt',118,1],[11.75,'go',112,1],[12.375,'m','fall',112,1],[13.8,'m','getup',112,1],[15.31,'m','dodge',103,1],[16.25,'m','punch',103,1],[16.9,'m','cross',103,1],
   [17.7,'go',109,1],[18.1,'m','uppercut',109,1],[19.0,'go',115,1],[19.45,'m','spinkick',115,1],[20.5,'guard',115,1],[21.0,'m','victory',115,1],[22.6,'m','victory',115,1],[24.4,'idle',115,1],[24.6,'m','victory',115,1],[26.2,'idle',115,1]],
  vil:[[0,'go',120,-1,1],[1.07,'m','haymaker',120,-1],[1.9,'go',114,-1],[2.26,'m','kick',114,-1],[3.0,'guard',114,-1],[3.425,'m','haymaker',114,-1],[4.67,'m','hurt',114,-1],[5.3,'go',128,-1],
   [5.75,'m','block',128,-1],[6.84,'m','hurt',131,-1],[7.4,'go',138,-1],[8.11,'m','hurt',138,-1],[8.8,'go',146,-1],[9.49,'m','dodge',146,-1],[10.45,'m','spinkick',146,-1],[11.5,'go',140,-1],
   [12.0,'m','haymaker',140,-1],[13.2,'go',131,-1],[15.15,'m','swing',131,-1],[16.44,'m','hurt',131,-1],[17.14,'m','hurt',131,-1],[17.9,'go',137,-1],[18.42,'m','hurt',137,-1],[19.2,'go',143,-1],
   [20.03,'m','fall',143,-1],[22.4,'m','getup',143,-1],[23.9,'go',290,-1,1]]};
 const MOOD={ins:[[0,'angry'],[11.0,'scared'],[11.75,'angry'],[12.4,'sad'],[14.3,'angry'],[20.5,'happy']],vil:[[0,'angry'],[4.67,'surprised'],[5.3,'angry'],[20.03,'sad'],[23.0,'scared']]};
 // hits: [t,kind,grade,attacker,height]  kind: hit/block/whiff/fall
 window.EV=[[1.45,'block',1,'vil',-30],[2.6,'whiff',1,'vil',-20],[3.8,'whiff',2,'vil',-34],[4.7,'hit',3,'ins',-40],[6.12,'block',1,'ins',-32],[6.87,'hit',2,'ins',-32],[8.14,'hit',2,'ins',-24],
  [9.71,'whiff',2,'ins',-34],[11.03,'hit',2,'vil',-30],[12.375,'hit',3,'vil',-30],[13.0,'fall',2,'ins',0],[15.53,'whiff',2,'vil',-20],[16.47,'hit',1,'ins',-32],[17.17,'hit',2,'ins',-32],[18.45,'hit',2,'ins',-40],[20.03,'hit',3,'ins',-30],[20.69,'fall',3,'vil',0]];
 window.ATK=[];Object.keys(S).forEach(id=>S[id].forEach(r=>{if(r[1]==='m'&&['punch','cross','uppercut','haymaker','kick','highkick','spinkick','swing'].indexOf(r[2])>=0)ATK.push([r[0]+.05,r[2],id]);}));
 const ent=id=>ents.find(e=>e.id===id);
 window.S=S;window.CON=[];EV.forEach((ev,j)=>{if(ev[1]!=='hit'&&ev[1]!=='block')return;const L=S[ev[3]];let ri=-1;L.forEach((q,i)=>{if(q[1]==='m'&&q[0]<=ev[0]+.05)ri=i;});if(ri>=0)CON.push({j,who:ev[3],ri,t0:L[ri][0],d:MOVES[L[ri][2]].d,best:-1e9});});
 const op=(img,x,y)=>x>=0&&y>=0&&x<img.w&&y<img.h&&img.d[(y*img.w+x)*4+3]>40;
 window.FRONT=function(e){const img=e.img;let bx=-1,by=0;for(let y=0;y<img.h;y++)for(let x=img.w-1;x>bx;x--)if(op(img,x,y)){bx=x;by=y;break;}return [bx-img.ox,GY+e.y-img.oy+by];};
 window.FRONTROW=function(e,wy){const img=e.img,r=Math.round(wy-(GY+e.y)+img.oy);let bx=-1e9;for(let y=r-3;y<=r+3;y++)for(let x=img.w-1;x>=0;x--)if(op(img,x,y)){bx=Math.max(bx,x);break;}if(bx<-1e8){for(let y=0;y<img.h;y++)for(let x=img.w-1;x>=0;x--)if(op(img,x,y)){bx=Math.max(bx,x);break;}}return bx-img.ox;};
 window.MEASURE=function(){const t=T-MT0;CON.forEach(c=>{if(t<c.t0||t>c.t0+c.d)return;const a=ent(c.who),b=ents.find(q=>q!==a);const [re,wy]=FRONT(a);if(re>c.best){const fx=a.x+a.dir*re,edge=b.x+(b.dir===a.dir?-1:1)*a.dir*-1*0;const bf=FRONTROW(b,wy);const bedge=b.x+b.dir*bf;c.best=re;c.tp=t;c.gap=(bedge-fx)*a.dir;c.fx=fx;c.fy=wy;c.dir=a.dir;}});};
 window.MOVEI=function(e){const t=T-window.MT0,L=S[e.id];let r=L[0],ri=0;L.forEach((q,i)=>{if(q[0]<=t){r=q;ri=i;}});e.ri=ri;const ml=MOOD[e.id];for(const q of ml)if(q[0]<=t)e.mood=q[1];
  const OX=(e.id==='ins'?-3.5:3.5)+(ADJ[e.id+':'+ri]||0);r=r.slice();if(typeof r[2]==='number')r[2]+=OX;else r[3]+=OX;
  let I;if(r[1]==='m'){const d=MOVES[r[2]].d;I=moveP({},r[2],Math.min(1,(t-r[0])/d),r[3],r[4]);}
  else if(r[1]==='go'||r[1]==='guard'){I=moveP({},'punch',0,r[2],r[3]);I.kp=r[1]==='go'?(r[4]?4:6):24;if(r[4]){I.run=1;delete I.hN;delete I.hF;delete I.hRel;}}
  else{I={x:r[2],dir:r[3],view:'q',nolife:0};}
  // weight: knockback slide (held until the receiver's next walk row) + squash on impact
  KB.filter(k=>k.who===e.id&&t>=k.t&&t<k.until).forEach(k=>{const q=Math.min(1,(t-k.t)/.3);I.x+=k.amt*(1-(1-q)*(1-q)*(1-q));const s=k.sq*Math.exp(-(t-k.t)/.09);I.sx=(I.sx||1)*(1+s);I.sy=(I.sy||1)*(1-s*.7);});
  return I;};
 // knockback table: [grade] -> world px pushed in the attacker's facing direction
 const KBA={1:3,2:7,3:12};window.KB=[];EV.forEach((ev,j)=>{if(ev[1]!=='hit'&&ev[1]!=='block')return;const rid=ev[3]==='ins'?'vil':'ins',adir=ev[3]==='ins'?1:-1,th=(ADJ.__t&&ADJ.__t[j]!=null)?ADJ.__t[j]:ev[0];
  let until=99;S[rid].forEach(q=>{if(q[1]==='go'&&q[0]>th+.4&&q[0]<until)until=q[0];});
  KB.push({who:rid,t:th,until,amt:adir*(ev[1]==='block'?2:KBA[ev[2]]),sq:ev[1]==='block'?.04:.06*ev[2]});});
 window.MT0=T;window.OUT=document.createElement('canvas');OUT.width=960;OUT.height=540;
 window.FX=[];window.W2O=(wx,wy)=>[((wx-cam.x)*cam.z+120)*4,((wy-cam.y)*cam.z+67.5)*4];
 window.drawOv=function(fz,fg,who){fz=fz==null?-1:fz;const c=OUT.getContext('2d'),t=T-MT0+(fz>0?fz/30*.4:0);c.imageSmoothingEnabled=false;c.drawImage(cv,0,0,960,540);
  FX.forEach(f=>{const d=t-f.t;const [x,y]=W2O(f.x,f.y);
   if(f.k==='hit'&&d<.2){const n=f.g>2?14:10,r1=6+d*(f.g>2?260:180),r2=r1+(f.g>2?30:20);c.strokeStyle='rgba(255,244,210,'+(1-d/.2)+')';c.lineWidth=f.g>2?5:3;for(let i=0;i<n;i++){const a=i/n*6.283+.2;c.beginPath();c.moveTo(x+Math.cos(a)*r1,y+Math.sin(a)*r1);c.lineTo(x+Math.cos(a)*r2,y+Math.sin(a)*r2);c.stroke();}}
   if(f.k==='block'&&d<.14){c.fillStyle='rgba(200,230,255,'+(1-d/.14)+')';for(let i=0;i<6;i++){const a=i/6*6.283;c.fillRect(Math.round(x+Math.cos(a)*(4+d*160)),Math.round(y+Math.sin(a)*(4+d*160)),6,6);}}
   if(f.k==='fall'&&d<.5){c.fillStyle='rgba(220,210,190,'+(.7*(1-d/.5))+')';for(let i=-4;i<=4;i++){const rr=6+d*60;c.fillRect(Math.round(x+i*rr*.9),Math.round(y-4-Math.abs(i)*2-d*30),8,8);}}
   if(f.k==='hit'&&f.g>2&&d<.25){const rr=8+d*150;c.strokeStyle='rgba(255,250,230,'+(1-d/.25)+')';c.lineWidth=3;c.beginPath();c.arc(x,y,rr,0,6.283);c.stroke();}
   if(f.k==='hit'&&f.g>=2&&d<.6){for(let i=0;i<(f.g>2?7:4);i++){const vx=f.dir*(90+i*37%80),vy=-120+i*53%90,px=x+vx*d*2.2,py=y+(vy*d+260*d*d)*2.2;c.fillStyle=i%2?'rgba(200,235,255,'+(1-d/.6)+')':'rgba(255,255,255,'+(1-d/.6)+')';c.fillRect(Math.round(px),Math.round(py),6,6);}}
   if(f.k==='hit'&&d>.02&&d<.45){const rc=ents.find(q=>q.id===f.rid);if(rc){const [fx,fy]=W2O(rc.x-f.dir*6,GY+rc.y);c.fillStyle='rgba(225,215,195,'+(.6*(1-d/.45))+')';for(let i=0;i<4;i++)c.fillRect(Math.round(fx-f.dir*(i*14+d*50)),Math.round(fy-6-i*3-d*25),8,8);}}});
  // weight: white silhouette on the receiver during hit-stop, inverted impact frame on hero hits
  if(fz>=0&&who){const rc=ents.find(q=>q.id===who);if(rc&&rc.img&&fz<(fg>2?3:2)){const im=rc.img,tc=document.createElement('canvas');tc.width=im.w;tc.height=im.h;const tx=tc.getContext('2d');tx.drawImage(spr(im),0,0);tx.globalCompositeOperation='source-in';tx.fillStyle='#fff';tx.fillRect(0,0,im.w,im.h);
    const [ox,oy]=W2O(rc.x,GY+rc.y);c.save();c.translate(Math.round(ox),Math.round(oy));c.scale(cam.z*4*(rc.dir<0?-1:1),cam.z*4);c.globalAlpha=fz===0?.85:.5;c.drawImage(tc,-im.ox,-im.oy);c.restore();}
   if(fg>2&&fz===0){c.globalCompositeOperation='difference';c.fillStyle='#fff';c.fillRect(0,0,960,540);c.globalCompositeOperation='source-over';}
   if(fg>2&&fz===1){c.fillStyle='rgba(255,255,255,.35)';c.fillRect(0,0,960,540);}}
  const txt=(s,x,y,sz,col)=>{c.font='bold '+sz+'px monospace';c.textAlign='center';c.lineWidth=sz/4;c.strokeStyle='#000';c.strokeText(s,x,y);c.fillStyle=col;c.fillText(s,x,y);};
  if(t<1.8){const a=Math.min(1,(1.8-t)/.4);c.globalAlpha=a;txt('ROUND 1',480,58,22,'#ffd166');txt('INSPECTOR FINE  vs  WARDEN TOCK',480,84,14,'#ffffff');c.globalAlpha=1;}
  if(t>=DUR-1.5){const a=Math.min(1,(t-DUR+1.5)/.7);c.fillStyle='rgba(8,10,20,'+a+')';c.fillRect(0,0,960,540);if(t>=DUR-1.0){txt('WINNER',500,315,26,'#ffd166');txt('INSPECTOR FINE',500,350,20,'#ffffff');}}
  return OUT.toDataURL('image/jpeg',.92).split(',')[1];};
},[ADJ,DUR]);}
(async()=>{const b=await chromium.launch();
 // dry runs: move each strike's attacker so the fist/foot tip sits 2 px inside the target's body or guard
 let ADJ={},CON=null,EVT=null;
 for(let it=0;it<8;it++){const p=await newPage(b);await setup(p,ADJ);
  for(let f=0;f<DUR*30;f++)await p.evaluate(()=>{window.__now+=1/30;window.__cb&&window.__cb();MEASURE();});
  EVT=await p.evaluate(()=>EV.map(e=>e[0]));CON=await p.evaluate(()=>CON.map(c=>({j:c.j,who:c.who,ri:c.ri,gap:c.gap,tp:c.tp,fx:c.fx,fy:c.fy,dir:c.dir})));await p.close();
  const err=c=>isFinite(c.gap)?c.gap+2:0,worst=Math.max(...CON.map(c=>Math.abs(err(c))));
  console.log('pass',it,'worst miss/overlap px',worst.toFixed(1),CON.map(c=>c.who[0]+c.ri+':'+c.gap.toFixed(1)).join(' '));
  if(worst<=1||it===7)break; // ship only measured positions
  // half steps, only on strikes still off: a full step overshoots when the fist row crosses from arm to body
  CON.forEach(c=>{if(Math.abs(err(c))<=1)return;const k=c.who+":"+c.ri;ADJ[k]=Math.max(-24,Math.min(24,(ADJ[k]||0)+.5*err(c)*c.dir));});}
 ADJ.__fx={};ADJ.__t={};CON.forEach(c=>{ADJ.__fx[c.j]=[c.fx,c.fy];if(Math.abs(c.tp-EVT[c.j])<.25)ADJ.__t[c.j]=c.tp;});
 const p=await newPage(b);await setup(p,ADJ);
 const FREEZE={1:3,2:5,3:9};const N=Math.round(DUR*30);let out=0;const log=[];
 for(let f=0;f<N;f++){const st=await p.evaluate(()=>{window.__now+=1/30;window.__cb&&window.__cb();MEASURE();return T-MT0;});
  let fr=0;const fired=await p.evaluate(({st})=>{const o=[];EV.forEach((e,j)=>{if(!e.done&&(ADJ.__t[j]!=null?ADJ.__t[j]:e[0])<=st){e.done=1;const atk=ents.find(q=>q.id===e[3]),rcv=ents.find(q=>q.id!==e[3]);const m=ADJ.__fx[j];const x=m?m[0]:(e[1]==='fall'?rcv.x:rcv.x-atk.dir*7),y=m?m[1]:GY+rcv.y+e[4];FX.push({k:e[1],g:e[2],t:st,x:x,y:y,dir:atk.dir,rid:rcv.id});o.push(e.slice(0,4).concat([rcv.id]));}});
    ATK.forEach(a=>{if(!a.done&&a[0]<=st){a.done=1;o.push([a[0],'swish',a[1],a[2]]);}});return o;},{st});
  let fg=0,fw=null;fired.forEach(e=>{let z=0;if(e[1]==='hit'||e[1]==='block'){z=e[1]==='block'?2:FREEZE[e[2]];if(z>fr){fr=z;fg=e[1]==='hit'?e[2]:0;fw=e[4];}}log.push({t:out/30,k:e[1],g:e[2],who:e[3],fz:z/30});});
  for(let r=0;r<=fr;r++){const img=await p.evaluate(([r,fr,fg,fw])=>drawOv(fr?r:-1,fg,fw),[r,fr,fg,fw]);fs.writeFileSync(`${DIR}/f${String(out).padStart(5,'0')}.jpg`,Buffer.from(img,'base64'));out++;}}
 const fin=await p.evaluate(()=>CON.map(c=>c.who[0]+c.ri+':'+(c.gap+2).toFixed(1)));console.log('final render, px off target per strike:',fin.join(' '));fs.writeFileSync('fight_events.json',JSON.stringify({frames:out,log,adj:ADJ}));console.log('frames',out,'dur',(out/30).toFixed(2));await b.close();})();
