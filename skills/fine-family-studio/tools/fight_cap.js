// 1v1 fight: node fight_cap.js outdir -> frames + fight_events.json (output-time events for audio)
const {chromium}=require('playwright');const fs=require('fs');const PAGE='file://'+(process.env.FF_PAGE||require('path').resolve(__dirname,'../assets/fine_family_pixel.html'));const DIR=process.argv[2]||'fframes';fs.mkdirSync(DIR,{recursive:true});
const INIT=()=>{window.__now=0;performance.now=()=>window.__now*1000;window.__cb=null;window.requestAnimationFrame=cb=>{window.__cb=cb;return 1;};Math.random=(function(){let s=99;return function(){s=(s*1664525+1013904223)%4294967296;return s/4294967296;};})();};
async function newPage(b){const p=await b.newPage({viewport:{width:1000,height:900}});p.on('pageerror',e=>console.log('PAGEERR',e.message));await p.addInitScript(INIT);await p.goto(PAGE);await p.waitForTimeout(500);return p;}
const CH=Object.fromEntries(Object.entries(require(require('path').resolve(process.argv[3]||__dirname+'/fight_choreo.js'))).filter(([k,v])=>typeof v!=='function'));   // helpers such as Choreo cannot cross into the page
const FREEZE={1:3,2:5,3:9},FZ=e=>e[1]==='hit'?FREEZE[e[2]]:e[1]==='block'?2:e[1]==='clash'?4:e[1]==='fall'&&e[5]==='slam'?5:e[1]==='beamclash'?4:0;
// sim length so the output is exactly FRAMES (default 900) frames: hit-stop frames and the slow-mo stretch both add output time
const SLOWX=CH.SLOW?(CH.SLOW[1]-CH.SLOW[0])*(1/CH.SLOW[2]-1):0;
const FRAMES=CH.FRAMES||900,DUR=(FRAMES-CH.EV.reduce((a,e)=>a+FZ(e),0))/30-SLOWX;
async function setup(p,ADJ){await p.evaluate(([ADJ,DUR_,CH])=>{window.ADJ=ADJ;window.DUR=DUR_;window.SLOW=CH.SLOW;window.CARD={title:CH.TITLE===undefined?'ROUND 1':CH.TITLE,sub:CH.SUB===undefined?'INSPECTOR FINE  vs  WARDEN TOCK':CH.SUB,win:CH.WINNER===undefined?'INSPECTOR FINE':CH.WINNER};
 mode='line';CIN=null;MOODS.angry=Object.assign({},MOODS.angry,{emote:null});const A=mkE('ins',CH.start.ins,1),V=mkE('vil',CH.start.vil,-1);ents=[A,V];A.mood='angry';V.mood='angry';window.SPRINK=(CH.SPRINK||[]).map(k=>Object.assign({},k));(CH.EXTRA||[]).forEach(q=>{const e=mkE(q.id,q.x,q.dir);e.mood=q.mood||'neutral';if(q.show!=null){e.showT=q.show;e.hidden=true;}if(q.hide!=null)e.hideT=q.hide;ents.push(e);});window.RAINT=CH.RAIN||null;window.TRUCK=CH.TRUCK||null;window.AMB=CH.AMB||null;window.COP=CH.COP||null;window.PARK=CH.PARK||[];window.CLOUDSHAD=CH.CLOUDSHAD||null;window.BUSK=CH.BUSK||null;window.FGFRAME=CH.FGFRAME||null;window.PERCH=CH.PERCH?Object.assign({},CH.PERCH):null;window.SNOWBALLS=(CH.SNOWBALLS||[]).map(q=>Object.assign({},q));window.TIPS=CH.TIPS||[];window.NEWS=CH.NEWS||null;window.CONFETTI=CH.CONFETTI||[];window.GUSTS=CH.GUSTS||[];window.TRAFFIC=CH.TRAFFIC||[];window.FLOCKS=CH.FLOCKS||[];window.BALLOONS=CH.BALLOONS||[];window.GRATES=CH.GRATES||[];window.SHUTTERS=(CH.SHUTTERS||[]).slice();window.OPENSIGN=CH.OPENSIGN||null;window.XING=CH.XING||null;window.SWEEP=CH.SWEEP||null;window.FOGBURN=CH.FOGBURN||null;window.DELIV=CH.DELIV||null;window.WINWAVE=CH.WINWAVE||[];window.DRIFT=CH.DRIFT||[];window.KITE=CH.KITE||null;window.VENDOR=CH.VENDOR||null;window.ROLLBALLS=(CH.ROLLBALLS||[]).map(b=>Object.assign({},b));window.HATS=(CH.HATS||[]).map(h=>Object.assign({},h));window.DOGS=(CH.DOGS||[]).map(d=>Object.assign({},d,{barks:(d.barks||[]).slice()}));window.MAILPOST=(CH.MAILPOST||[]).map(m=>Object.assign({},m));window.MAILPOST=(CH.MAILPOST||[]).map(m=>Object.assign({},m));window.RAINBOW=CH.RAINBOW!=null?CH.RAINBOW:null;window.CLUE=CH.CLUE||null;window.PIGEONS=(CH.PIGEONS||[]).map(x=>typeof x==='number'?{x}:Object.assign({},x));window.FEED=CH.FEED||null;window.LAMPS=CH.LAMPS||null;window.GURNEY=CH.GURNEY||null;window.LADDER=CH.LADDER||null;window.GEYSER=(CH.GEYSER||[]).map(g=>Object.assign({},g));(CH.PROPS||[]).forEach(q=>{const it=spawnItem(q.k,q.x,q.y||0);it.z=0;it.vz=0;});if((CH.PROPS||[]).length)items=items.filter(it=>!(['coffee','paper','ball'].includes(it.k)&&!it.holder&&(CH.PROPS||[]).some(q=>q.k!==it.k&&Math.abs(q.x-it.x)<26)));   /* default street litter never sits on furniture */(CH.RIDERS||[]).forEach(q=>{const it=spawnItem('bike',q.x,0);it.x=q.x;it.y=-5.6;it.z=0;it.vz=0;it.rider=q.id;});
 const S=CH.S,MOOD=CH.MOOD;window.EV=CH.EV.map(e=>e.slice());
 window.ATK=[];Object.keys(S).forEach(id=>S[id].forEach(r=>{if(r[1]==='m'&&['punch','cross','uppercut','haymaker','kick','highkick','spinkick','swing','tackle','flykick','sweep','knee','elbow','headbutt','grab','tacklefall','wallkick'].indexOf(r[2])>=0)ATK.push([r[0]+.05,r[2],id]);}));
 const ent=id=>ents.find(e=>e.id===id);
 window.S=S;window.CON=[];EV.forEach((ev,j)=>{if(ev[1]!=='hit'&&ev[1]!=='block'&&ev[1]!=='clash'||ev[6]==='ranged')return;const L=S[ev[3]];let ri=-1;L.forEach((q,i)=>{if(q[1]==='m'&&q[0]<=ev[0]+.05)ri=i;});if(ri>=0)CON.push({j,who:ev[3],ri,t0:L[ri][0],d:MOVES[L[ri][2]].d/(L[ri][5]||1),te:ev[5]==='nokb'?ev[0]+.08:1e9,best:-1e9});});
 const op=(img,x,y)=>x>=0&&y>=0&&x<img.w&&y<img.h&&img.d[(y*img.w+x)*4+3]>40;
 window.FRONT=function(e){const img=e.img;let bx=-1,by=0;for(let y=0;y<img.h;y++)for(let x=img.w-1;x>bx;x--)if(op(img,x,y)){bx=x;by=y;break;}return [bx-img.ox,GY+e.y-img.oy+by];};
 window.FRONTROW=function(e,wy){const img=e.img,r=Math.round(wy-(GY+e.y)+img.oy);let bx=-1e9;for(let y=r-3;y<=r+3;y++)for(let x=img.w-1;x>=0;x--)if(op(img,x,y)){bx=Math.max(bx,x);break;}if(bx<-1e8){for(let y=0;y<img.h;y++)for(let x=img.w-1;x>=0;x--)if(op(img,x,y)){bx=Math.max(bx,x);break;}}return bx-img.ox;};
 window.MEASURE=function(){const t=T-MT0;CON.forEach(c=>{if(t<c.t0||t>c.t0+c.d||t>c.te)return;const a=ent(c.who),b=ents.find(q=>q!==a);const [re,wy]=FRONT(a);if(re>c.best){const fx=a.x+a.dir*re,edge=b.x+(b.dir===a.dir?-1:1)*a.dir*-1*0;const bf=FRONTROW(b,wy);const bedge=b.x+b.dir*bf;c.best=re;c.tp=t;c.gap=(bedge-fx)*a.dir;c.fx=fx;c.fy=wy;c.dir=a.dir;}});};
 window.STARTLE=function(t,e){let st=null;EV.forEach(q=>{const loud=q[1]==='horn'||q[1]==='burst'||q[1]==='beamclash'||q[1]==='clash'||q[1]==='pop'||(q[1]==='hit'&&q[2]>=3)||(q[1]==='fall'&&q[5]==='slam');if(loud&&q[0]<=t&&t<q[0]+.55)st=t-q[0];});return st;};
 window.LOOKAT=function(t,t0){let lk=null;EV.forEach(q=>{if(q[1]==='look'&&q[0]<=t&&t<q[0]+2.5&&q[0]>=t0-2.5)lk=q[4];});return lk;};
 window.MOVEI=function(e){const t=T-window.MT0,L=(S[e.id]&&S[e.id].length)?S[e.id]:[[0,'idle',e.x,e.dir]];let r=L[0],ri=0;L.forEach((q,i)=>{if(q[0]<=t){r=q;ri=i;}});e.ri=ri;const ml=MOOD[e.id]||[];for(const q of ml)if(q[0]<=t)e.mood=q[1];
  const OX=(e.id==='ins'?-3.5:e.id==='vil'?3.5:0)+(ADJ[e.id+':'+ri]||0);r=r.slice();if(typeof r[2]==='number')r[2]+=OX;else r[3]+=OX;
  if(e._cl&&r[1]!=='enter'&&r[1]!=='exit'){e.clip=null;e.inP=null;e.dsc=1;e._cl=0;}
  e.dashing=r[1]==='dash';let I;if(r[1]==='m'){const d=MOVES[r[2]].d/(r[5]||1);I=moveP({},r[2],Math.min(1,(t-r[0])/d),r[3],r[4]);}
  else if(r[1]==='go'||r[1]==='guard'||r[1]==='dash'){I=moveP({},'punch',0,r[2],r[3]);I.kp=r[1]==='dash'?14:24;
   /* go: eased walk/run from where the row starts - natural speed (walk 40 px/s, run 80), smooth start and stop, sped up only as much as the next row needs (no exponential snap that made people seem to teleport) */
   if(r[1]==='go'){if(!e._go||e._go.ri!==ri)e._go={ri,x0:e.x};const x0=e._go.x0,dist=Math.abs(r[2]-x0),nx=L[ri+1]?L[ri+1][0]:1e9,vn=r[4]?80:40,
     dur=Math.max(.2,Math.min(dist/vn+.3,nx-r[0]-.05)),q=Math.min(1,Math.max(0,(t-r[0])/dur)),ez=q*q*(3-2*q);I.x=x0+(r[2]-x0)*ez;I.kp=60;{/* face the way you walk: only short steps (<=24 px, or <=48 px for a fighter squared up to the opponent) may backpedal; anything longer turns around first */const mdir=r[2]>x0?1:-1;if(q<1&&dist>4&&mdir!==I.dir){const opp=(e.id==='ins'||e.id==='vil')?ents.find(o=>o.id===(e.id==='ins'?'vil':'ins')):null,sq=opp&&!opp.hidden&&Math.abs(opp.x-x0)<70;if(dist>(sq?48:24))I.dir=mdir;}}{/* pass behind: a walker eases into the back lane (y -4) while passing a standing person, then back */let pk=0;if(q>0&&q<1&&dist>20)ents.forEach(o=>{if(o===e||o.hidden||o.id==='vil'&&e.id==='ins')return;const dx=Math.abs(o.x-I.x);if(o.ri!=null&&S[o.id]&&S[o.id][o.ri]&&S[o.id][o.ri][1]==='go'&&Math.abs(o.vx||0)>2)return;pk=Math.max(pk,Math.min(1,Math.max(0,(22-dx)/8)));});e._pb=(e._pb||0)+(pk-(e._pb||0))*.15;if(e._pb>.01)I.y=(I.y||0)-4*e._pb;}if(q>0&&q<1&&dist>8){const sg=(r[2]>x0?1:-1)*(I.dir||e.dir||1),bl=Math.sqrt(4*q*(1-q));I.ln=(I.ln||0)+(r[4]?.16:.07)*sg*(1-2*q)*bl;}if(typeof dustAt==='function'&&q>0&&q<1&&((window.WET||0)>.3||r[4])){const st=Math.floor(Math.abs(I.x-x0)/(r[4]?15:11));if(st!==e._go.st){e._go.st=st;dustAt(I.x-(r[2]>x0?2:-2),GY+(e.y||0));}}   /* footfalls: splash on wet ground (walk or run), dust on dry runs */
     if(r[4]&&dist>20&&typeof dustAt==='function'){const ft=GY+(e.y||0),bx=e.x-(r[2]>x0?3:-3);if(q>.02&&!e._go.d0){e._go.d0=1;dustAt(bx,ft);dustAt(bx,ft);}if(q>.93&&!e._go.d1){e._go.d1=1;dustAt(e.x+(r[2]>x0?4:-4),ft);dustAt(e.x,ft);}}if(q>=1){const lk=LOOKAT(t,r[0]);if(lk!=null&&Math.abs(lk-e.x)>6)I.dir=lk>e.x?1:-1;}}if(r[4]||r[1]==='dash'){I.run=1;delete I.hN;delete I.hF;delete I.hRel;}}
  else if(r[1]==='enter'||r[1]==='exit'){/* through a shop door: face it (back view), door swings open, walk in shrinking into the doorway (page door clip); exit is the reverse */
   let d=null,bd=1e9;(typeof doors!=='undefined'?doors:[]).forEach(q=>{const dd=Math.abs(q.x+q.w/2-r[2]);if(dd<bd){bd=dd;d=q;}});if(bd>30)d=null;const cx=d?d.x+d.w/2:r[2],k=t-r[0];I={x:cx,dir:r[3],view:'b',nolife:0,kp:22,fv:14};
   if(r[1]==='enter'){if(d)d.tgt=k<2.3?1:0;const p=Math.max(0,Math.min(1,(k-.5)/1.5));I.y=-12*p;if(d&&p>0&&p<1){e.clip=d;e.inP=p;e.dsc=1-.36*p;e._cl=1;}else if(e._cl){e.clip=null;e.inP=null;e.dsc=1;}}
   else{if(d)d.tgt=k<2.2?1:0;const p=Math.max(0,Math.min(1,(k-.4)/1.5));I.view=p>0?'f':'b';I.y=-12+12*p;if(d&&p<1){e.clip=d;e.inP=1-p;e.dsc=.64+.36*p;e._cl=1;}else if(e._cl){e.clip=null;e.inP=null;e.dsc=1;e._cl=0;}}}
  else if(r[1]==='ride'){/* cycling: [t,'ride',x1,dir,speed] - side view, seated, pedalling; the rider's bike item (spawned from CH.RIDERS) moves with them */
   const L2=S[e.id];let x0=e._rx0;if(e._rri!==ri){e._rri=ri;x0=e._rx0=e.x;}const v=r[4]||55,x=x0+Math.sign(r[2]-x0)*Math.min(Math.abs(r[2]-x0),(t-r[0])*v);I={x,y:-5,dir:r[2]>x0?1:-1,view:'s',bob:9,pedal:1,kp:80,nolife:0,mood:'happy'};
   const bk=items.find(q=>q.rider===e.id);if(bk){bk.x=x+(r[2]>x0?1:-1)*1;bk.y=-5.6;bk.z=0;bk.flip=r[2]<x0;}}
  else if(r[1]==='cross'){/* cross the road in depth: [t,'cross',x,dir,'out'|'in'] - out walks from the kerb toward camera (front view) off the bottom; in walks up from the road to the pavement (back view). Feet alternate, slight size gain when nearer */
   const k=t-r[0],D=22,dur=2.6,p=Math.max(0,Math.min(1,k/dur)),out=r[4]!=='in',yy=out?D*p:D*(1-p),ph=k*4.2*Math.PI,l1=Math.max(0,Math.sin(ph))*2.5,l2=Math.max(0,-Math.sin(ph))*2.5,mv=p>0&&p<1;
   I={x:r[2],dir:r[3],view:out?'f':'b',y:yy,nolife:0,bob:mv?Math.round(Math.abs(Math.cos(ph))):0,dsc:1+yy*.005};if(mv){I.fN=[-3,-l1];I.fF=[3,-l2];I.hRel=1;I.hN=[-.15,.75+.15*Math.sin(ph)];I.hF=[.15,.75-.15*Math.sin(ph)];}}
  else if(r[1]==='holddoor'){/* hold a shop door open: [t,'holddoor',hx,dir,doorX] - stand beside the door, turned to it, near arm out flat on the door; the door stays open while the row lasts */
   (typeof doors!=='undefined'?doors:[]).forEach(q=>{if(Math.abs(q.x+q.w/2-r[4])<14)q.tgt=1;});const lk=LOOKAT(t,r[0]);I={x:r[2],dir:r[3],view:'q',nolife:1,hRel:1,hN:[1.15,.3],reach:1.05,hdN:'open',ln:.06};if(lk!=null&&Math.abs(lk-r[2])>6&&t-r[0]>.6)I.mood='happy';}
  else if(r[1]==='window'){/* window shopping: back to camera, leaning toward the glass, small head bob as they browse */I={x:r[2],dir:r[3],view:'b',y:-3,ln:.07,bob:Math.round(Math.max(0,Math.sin((t-r[0])*1.3))),nolife:0};}
  else if(r[1]==='lean'){/* lean on the shop wall: back lane, slight lean back, arms folded, one foot flat against the wall */I={x:r[2],dir:r[3],view:'f',ln:-.06,y:-2,nolife:0};const lk=LOOKAT(t,r[0]);if(lk!=null&&Math.abs(lk-e.x)>6){I.view='q';I.dir=lk>e.x?1:-1;}}
  else if(r[1]==='kerb'){/* sit on the kerb edge: seat on the pavement lip, feet down on the road */I={x:r[2],dir:r[3],view:'f',bob:11,ln:.06,y:6,hRel:1,hN:[.25,.55],hF:[.25,.55],hdN:'relax',hdF:'relax',nolife:0};const lk=LOOKAT(t,r[0]);if(lk!=null&&Math.abs(lk-e.x)>6){I.view='q';I.dir=lk>e.x?1:-1;}}
  else if(r[1]==='feed'){/* feed pigeons from the bench: [t,'feed',x,dir] - seated, turned to the birds, the near hand dips into the bag and flicks crumbs out every 1.6 s (page draws the crumbs from window.FEED) */
   const k=((t-r[0])%1.6)/1.6,fl=k<.25?k/.25:k<.45?1-(k-.25)/.2:0;I={x:r[2],dir:r[3],view:'q',bob:10,ln:.04+.05*fl,y:3,nolife:0,hRel:1,hN:[.15+.75*fl,.55-.55*fl],hF:[.3,.55],hdN:fl>.5?'open':'fist',hdF:'fist'};}
  else if(r[1]==='read'){/* read a newspaper on the bench: [t,'read',x,dir] - seated front view, paper up at chest, small head tilt down, a page turn every 5 s (sound EV 'page') */
   const k=t-r[0],pt=(k%5)/5;I={x:r[2],dir:r[3],view:'f',bob:10,ln:-.02,y:3,nolife:0,paper:1,ptn:pt>.86?(pt-.86)/.14:0,hRel:1,hN:[.55,.35],hF:[.55,.35],hdN:'open',hdF:'open'};}
  else if(r[1]==='sweep'){/* sweep leaves: [t,'sweep',x0,dir,x1] - side view, bent forward, hands low on a broom; 1.2 s strokes, steps forward only on the push so the broom front ends at x1 */
   const k=Math.max(0,t-r[0]),ph=(k%1.2)/1.2,n=Math.floor(k/1.2),push=ph<.55,sp=6,full=Math.abs(r[4]-r[2])-16,stepd=Math.min(full,(n+(push?ph/.55:1))*sp),done=stepd>=full;
   const st=done?0:(push?ph/.55:1-(ph-.55)/.45);I={x:r[2]+r[3]*stepd,dir:r[3],view:'s',ln:.14+.04*st,bob:2,nolife:0,broom:1,swk:st,hRel:1,hN:[.55+.3*st,.55],hF:[.25+.3*st,.35],hdN:'fist',hdF:'fist'};}
  else if(r[1]==='carin'){/* get into a car at x: [t,'carin',x,dir] - turn to the open door (back view), step up and duck in over .7 s (rise, shrink into the cabin); hide the id at t+.75 */
   const k=Math.min(1,Math.max(0,(t-r[0])/.7)),ez=k*k*(3-2*k);I={x:r[2],dir:r[3],view:'b',y:-6*ez,bob:Math.round(5*ez),ln:.12*ez,nolife:0,dsc:1-.3*ez,hRel:1,hN:[.35,-.35],hF:[.2,.4]};}
  else if(r[1]==='busk'){/* busking: [t,'busk',x,dir] - three-quarter view, far hand up the guitar neck, near hand strumming at the hip (1.6 strums/s), body bobbing to the beat; the guitar and case are drawn by the page (window.BUSK) */
   const st=Math.sin(t*2*Math.PI*1.6);I={x:r[2],dir:r[3],view:'q',nolife:1,hRel:1,hN:[.28,.62+.05*st],hF:[.98,.02],reach:1,hdN:'fist',hdF:'fist',bob:Math.round(Math.max(0,Math.sin(t*2*Math.PI*.8))),ln:.03,happy:1};}
  else if(r[1]==='tip'){/* drop a coin: [t,'tip',x,dir] - stop facing the case, near hand reaches out and down, flicks the coin at .35 s, returns, small smile */
   const k=Math.min(1,Math.max(0,(t-r[0])/.9)),rch=k<.4?k/.4:k<.6?1:Math.max(0,1-(k-.6)/.4);I={x:r[2],dir:r[3],view:'q',nolife:1,hRel:1,hN:[.35+.6*rch,.55-.25*rch],reach:1,hdN:'open',happy:k>.4?1:0,ln:.05*rch};}
  else if(r[1]==='carout'){/* climb out of a car door at x: [t,'carout',x,dir] - mirror of carin: rise out of the cabin (small, raised) and step down to the kerb over .7 s, facing the street side */
   const k=Math.min(1,Math.max(0,(t-r[0])/.7)),ez=1-(1-k)*(1-k);I={x:r[2],dir:r[3],view:'q',y:-6*(1-ez),bob:Math.round(5*(1-ez)),ln:.12*(1-ez),nolife:0,dsc:.7+.3*ez,hRel:1,hN:[.5,-.3+.6*ez],hF:[.2,.4]};}
  else if(r[1]==='sit'){/* sit on a bench/chair at x: three-quarter profile, hips dropped onto the seat, thighs level, shins down to feet planted forward (knees fold via leg IK), back upright, hands resting on the thighs; settles in over .5 s */
   const k=Math.min(1,Math.max(0,(t-r[0])/.5)),ez=k*k*(3-2*k);const lk=LOOKAT(t,r[0]);let dr=r[3];if(lk!=null&&Math.abs(lk-e.x)>6)dr=lk>e.x?1:-1;
   I={x:r[2],dir:dr,view:'q',bob:Math.round(7*ez),ln:.06-.1*ez,y:r[4]!=null?r[4]:-2,nolife:0,fN:[7*ez,3*ez],fF:[5*ez,3*ez],hRel:1,hN:[.35,.72],hF:[.28,.72],hdN:'relax',hdF:'relax'};}
  else{I={x:r[2],dir:r[3],view:'q',nolife:0};
   /* attention: an idle character faces the latest look event (EV kind look, x in slot 4) for 2.5 s */
   const lk=LOOKAT(t,r[0]);if(lk!=null&&Math.abs(lk-e.x)>6)I.dir=lk>e.x?1:-1;
   /* startle: bystanders (not the two fighters) flinch for ~.5 s after a loud hit, burst, clash or slam */
   if(e.id!=='ins'&&e.id!=='vil'){const k=STARTLE(t,e);if(k!=null){const f=Math.sin(Math.min(1,k/.55)*Math.PI);Object.assign(I,{hRel:1,hN:[.45,-.95],hF:[.6,-.9],hdN:'open',hdF:'open',mouth:5,brow:2,hop:3*Math.max(0,1-k/.2),ln:-.12*f,sy:1-.04*f});}
    /* idle life: after 2 s still, extras glance back, chat with an idle neighbour (face + talk), or point now and then; never during a look or startle */
    else if(lk==null&&t-r[0]>2){const it=t-r[0],h=[...e.id].reduce((a,c)=>a+c.charCodeAt(0),0),P=5+(h%4)*.8,ph=(it+h*.53)%P;
     const nb=ents.find(o=>o!==e&&!o.hidden&&o.id!=='ins'&&o.id!=='vil'&&Math.abs(o.x-e.x)<46&&Math.abs(o.x-e.x)>8&&o.ri!=null&&S[o.id]&&S[o.id][o.ri]&&S[o.id][o.ri][1]==='idle');
     if(nb&&h%2===0){if(ph<P*.6){I.dir=nb.x>e.x?1:-1;if(ph%1.7<.9)I.talk=1;}}
     else if(nb&&ph<P*.6)I.dir=nb.x>e.x?1:-1;
     else if(ph<1)I.dir=-r[3];
     else if(Math.floor((it+h*.53)/P)%3===1&&ph>2.2&&ph<2.2+MOVES[(FXS.summer&&!night?['fanself','wipebrow','watch','fanself']:['watch','stretch','yawn','sneeze'])[(h+Math.floor((it+h*.53)/P))%4]].d&&(L[ri+1]?L[ri+1][0]:1e9)>t+2.6){/* fidgets: now and then an extra checks a watch, stretches, yawns or sneezes (sneeze sound) */const fn=(FXS.summer&&!night?['fanself','wipebrow','watch','fanself']:['watch','stretch','yawn','sneeze'])[(h+Math.floor((it+h*.53)/P))%4],q=(ph-2.2)/MOVES[fn].d;Object.assign(I,moveP({},fn,q,r[2],I.dir));I.view='q';if(fn==='wipebrow'&&q>.62&&!e['_wb'+Math.floor((it+h*.53)/P)]){e['_wb'+Math.floor((it+h*.53)/P)]=1;for(let z=0;z<3;z++)PD.push({x:e.x+e.dir*16,y:GY+(e.y||0)-30,vx:e.dir*(20+z*12),vy:-20+z*8,l:.45,t:0,c:'#bfe3ff'});}if(fn==='sneeze'&&q>.36&&!e['_sn'+Math.floor((it+h*.53)/P)]){e['_sn'+Math.floor((it+h*.53)/P)]=1;(window.SFXQ=window.SFXQ||[]).push('sneeze');}}
     else if(h%5===1&&ph>2&&ph<2.9){I.hRel=1;I.hN=[1.1,-.42];I.reach=1.5;I.hdN='point';}}
    /* parting: bystanders already standing where a vehicle parks step aside before it arrives and stay clear until it leaves */
    [window.TRUCK,window.AMB,window.COP,window.NEWS].forEach(v=>{if(!v||v.x1==null)return;if(e.showT!=null&&e.showT>v.t-.6)return;const lv=v.t2!=null?v.t2:999;if(t<v.t-.6||t>lv+1.6)return;
     /* the whole group on each side shuffles together (keeps spacing): shift = deepest intruder's distance into the 34 px door zone */
     const rx=o=>{const q=S[o.id]&&S[o.id][o.ri];return q&&q[1]==='idle'?q[2]:null;},d=r[2]-v.x1,sg=d<0?-1:1;
     let amt=0;ents.forEach(o=>{if(o.id==='ins'||o.id==='vil'||(o.showT!=null&&o.showT>v.t-.6))return;const x=rx(o);if(x==null)return;const dd=x-v.x1;if((dd<0?-1:1)===sg&&Math.abs(dd)<34)amt=Math.max(amt,34-Math.abs(dd));});
     if(amt<=0||Math.abs(d)>34+amt+40)return;
     const qi=Math.min(1,(t-v.t+.6)/.9),qo=t>lv+.6?Math.max(0,1-(t-lv-.6)):1,q=Math.min(qi,qo),ez=q*q*(3-2*q);I.x=r[2]+sg*amt*ez;});}}
  /* ice cream: after CH.CONES[id] they hold a cone at the chest and lick it every ~4 s (not mid-move) */
  if(CH.CONES&&CH.CONES[e.id]!=null&&t>=CH.CONES[e.id]&&r[1]!=='m'){const ph=(t-CH.CONES[e.id])%4.1,lk=r[1]!=='go'&&ph>2.9&&ph<3.9;I.cone=lk?2:1;I.hRel=1;I.hdN='fist';I.hN=lk?[.3,-.88]:[.42,-.38];}
  /* coffee: after CH.CUPS[id] they carry a cup; idle (not mid-move) they hold it at the chest and sip every ~5 s */
  if(CH.CUPS&&CH.CUPS[e.id]!=null&&t>=CH.CUPS[e.id]&&r[1]!=='m'&&r[1]!=='enter'&&r[1]!=='exit'){const h=[...e.id].reduce((a,c)=>a+c.charCodeAt(0),0),ph=(t-CH.CUPS[e.id]+h%3)%5.2,sip=r[1]!=='go'&&ph>3.9&&ph<5;I.cup=sip?2:1;I.hRel=1;I.hdN='fist';I.hN=sip?[.3,-.88]:[.42,-.38];if(sip){I.pitch=-.12;}}
  /* balloon seller: an idle holder keeps the near fist at shoulder height (strings go up from it) */
  if((CH.BALLOONS||[]).some(q=>q.id===e.id)&&r[1]!=='m'){I.hRel=1;I.hN=[.35,-.55];I.hdN='fist';}
  if(CH.KITE&&CH.KITE.id===e.id&&t>=CH.KITE.t&&r[1]!=='m'){I.hRel=1;I.hN=[.55,-.85];I.hdN='fist';if(r[1]==='idle'||!r[1])I.view=I.view==='f'?'q':I.view;}   /* kite flyer: near hand up holding the line */
  /* umbrellas: bystanders (not the fighters, not mid-move) open one ~.4-.9 s after rain starts and close it when it stops */
  const SU=(CH.SHAREUMB||[]).find(q=>q.a===e.id||q.b===e.id);
  if(SU&&r[1]!=='m'&&FXS.rain&&!FXS.snow){/* shared umbrella: a holds it high and tilted over b (canopy shifted toward b, wider); b tucks in close, near arm hooked into a's */const o=ents.find(q=>q.id===(SU.a===e.id?SU.b:SU.a));if(SU.a===e.id){I.umb=1;I.umbW=1.2;I.umbDX=o?(o.x-e.x)*.5:0;I.hRel=1;I.hN=[.35,-1.1];I.hdN='fist';}else{I.hRel=1;I.hN=[.25,.25];I.hdN='relax';if(o&&r[1]==='idle')I.dir=o.dir;}}
  else if(e.id!=='ins'&&e.id!=='vil'&&!/^(cop|co2|med|me2|fir|fi2)$/.test(e.id)&&['m','carin','sweep','feed','read','window','cross','ride'].indexOf(r[1])<0&&FXS.rain&&!FXS.snow){   /* on-duty crews and busy hands never open an umbrella */if(e._rt==null)e._rt=t;const k=t-e._rt-.4-((e.id.charCodeAt(0)*7)%5)*.1;if(k>0){I.umb=Math.min(1,k/.45);I.hRel=1;I.hN=[.3,-1.0];I.hdN='fist';}}else e._rt=null;
  // weight: knockback slide (held until the receiver's next walk row) + squash on impact
  KB.filter(k=>k.who===e.id&&t>=k.t&&t<k.until).forEach(k=>{const q=Math.min(1,(t-k.t)/(k.air?.5:.3));I.x+=k.amt*(1-(1-q)*(1-q)*(1-q));if(k.air)I.hop=(I.hop||0)+k.air*Math.sin(Math.PI*Math.min(1,(t-k.t)/.5));const s=k.sq*Math.exp(-(t-k.t)/.09);I.sx=(I.sx||1)*(1+s);I.sy=(I.sy||1)*(1-s*.7);});
  return I;};
 // knockback table: [grade] -> world px pushed in the attacker's facing direction
 const KBA={1:3,2:7,3:12};window.KB=[];EV.forEach((ev,j)=>{if(ev[1]==='clash'){['ins','vil'].forEach(id=>{let until=99;S[id].forEach(q=>{if((q[1]==='go'||q[1]==='dash')&&q[0]>ev[0]+.4&&q[0]<until)until=q[0];});KB.push({who:id,t:ev[0],until,amt:id==='ins'?-6:6,sq:.08});});return;}
  if(ev[1]!=='hit'&&ev[1]!=='block'||ev[5]==='nokb')return;const rid=ev[3]==='ins'?'vil':'ins',adir=(()=>{let d=ev[3]==='ins'?1:-1;S[ev[3]].forEach(q=>{if(q[0]<=ev[0])d=q[1]==='m'?q[4]:q[3];});return d;})(),th=(ADJ.__t&&ADJ.__t[j]!=null)?ADJ.__t[j]:ev[0];
  let until=99;S[rid].forEach(q=>{if((q[1]==='go'||q[1]==='dash')&&q[0]>th+.4&&q[0]<until)until=q[0];});
  const L=ev[5]==='launch';KB.push({who:rid,t:th,until,amt:adir*(ev[1]==='block'?2:L?12:KBA[ev[2]]),air:L?20:0,sq:ev[1]==='block'?.04:.06*ev[2]});});
 // silhouette of a fighter's current sprite in one colour (white flash, black impact frame, afterimage)
 window.SIL=function(c,q,col,al){const im=q.img;if(!im)return;const tc=document.createElement('canvas');tc.width=im.w;tc.height=im.h;const tx=tc.getContext('2d');tx.drawImage(spr(im),0,0);if(col){tx.globalCompositeOperation='source-in';tx.fillStyle=col;tx.fillRect(0,0,im.w,im.h);}
  const [ox,oy]=W2O(q.x,GY+q.y);c.save();c.translate(Math.round(ox),Math.round(oy));c.scale(cam.z*4*(q.dir<0?-1:1),cam.z*4);c.globalAlpha=al;c.drawImage(tc,-im.ox,-im.oy);c.restore();};
 // ---- camera: shot list over the engine camera (crisp pixel renders, no scaling) ----
 const CAM=CH.CAM||[[0,'wide']];let camI=-1;window.PUNCH=null;const CB={x:120,y:67.5,z:1,rot:0};window.CAMTY='wide';window.CAMWHO=null;
 const _cu=camUpdate;window.camUpdate=function(dt){_cu(dt);const t=T-MT0;let i=0;CAM.forEach((q,j)=>{if(q[0]<=t)i=j;});const [,ty,o0]=CAM[i],o=o0||{};const _ez=ty==='push';
  const A=ents[0],B=ents[1],mx=(A.x+B.x)/2,W=o.who?ents.find(q=>q.id===o.who):null;let x=o.x!=null?o.x:mx+(o.lead||0),z=1,y;   // o.x: lock the shot on a world x (staged scenes)
  if(ty==='wide'){z=o.z||1;y=GY+12-67.5/z;}
  else if(ty==='two'||ty==='track'){if(o.a&&o.b){const a2=ents.find(q=>q.id===o.a),b2=ents.find(q=>q.id===o.b);if(a2&&b2){x=(a2.x+b2.x)/2+(o.lead||0);z=o.z||Math.max(1.3,Math.min(2.2,210/(Math.abs(a2.x-b2.x)+90)));}}else z=o.z||1.6;y=GY+8-67.5/z;}   /* two-shot: o.a/o.b frame two given people, zoom fits their spacing */
  else if(ty==='push'){/* slow push-in (staged scenes): from z0 to z1 over d s (min 3 s, smoothstep), centred on o.who or o.x; continuous, no cut */const tt=CAM[i][0],d=Math.max(3,o.d||5),q=Math.min(1,Math.max(0,(t-tt)/d)),e2=q*q*(3-2*q);z=(o.z0||1)+((o.z1||1.6)-(o.z0||1))*e2;const px=W?W.x:(o.x!=null?o.x:mx),x0=o.from!=null?o.from:px;x=x0+(px-x0)*e2;y=GY+8-67.5/z;}
  else if(ty==='face'){z=o.z||4.2;x=W.x+W.dir*3;y=GY+W.y-(W.S.s>1.05?45:43);}
  else if(ty==='floor'){z=2.2;x=W.x;y=GY+3-67.5/z;}
  else if(ty==='ots'){/* over-the-shoulder (2D): steady z 1.9 framing with o.a ~19% from the near frame edge and o.b in the open space; ground kept in (feet visible) */const a2=ents.find(q=>q.id===o.a),b2=ents.find(q=>q.id===o.b);z=o.z||1.9;if(a2&&b2){const sg=b2.x>=a2.x?1:-1,hw=120/z;x=a2.x+sg*hw*(o.k||.62);}y=GY+8-67.5/z;}
  else if(ty==='low'){/* low-angle reveal: ground pinned to the frame bottom (feet always in), zoom eases from z0 (legs) to z1 (whole figure towering, low horizon); steady, no tilt */const tt=CAM[i][0],d=Math.max(2.5,o.d||3.5),q=Math.min(1,Math.max(0,(t-tt)/d)),e2=q*q*(3-2*q);z=(o.z0||3)+((o.z1||1.8)-(o.z0||3))*e2;x=(W?W.x:(o.x!=null?o.x:mx))+(o.lead||0);y=GY+3-67.5/z;}
  else if(ty==='dolly'){/* lateral dolly: camera glides beside o.who at z (default 1.5), leading ~28% of the half-width in the walking direction (measured motion), heavy damping so it starts and stops smoothly; steady, no shake */z=o.z||1.5;if(W){if(dt>0){const v=W._dpx!=null?W.x-W._dpx:0;W._dpx=W.x;W._dl=(W._dl||0)+((Math.abs(v)>.03?Math.sign(v):0)*(120/z)*.28-(W._dl||0))*.035;}x=W.x+(W._dl||0);}y=GY+8-67.5/z;}
  else if(ty==='hero'){z=1.55;x=W.x;y=GY+4-67.5/z;}   // room above for the victory jump
  let rot=o.tilt||0;
  window.CAMTY=ty;window.CAMWHO=W;
  if(i!==camI){camI=i;if(!o.ease&&!_ez)Object.assign(CB,{x,y,z,rot});}
  if(dt>0){const f=o.ease?.07:ty==='dolly'?.08:.25;CB.x+=(x-CB.x)*f;CB.y+=(y-CB.y)*f;CB.z+=(z-CB.z)*f;CB.rot+=(rot-CB.rot)*f;}   // frozen re-renders (dt 0) keep the base still
  // punch-in is applied on top of the base shot every frame, never accumulated into it
  cam.x=CB.x;cam.y=CB.y;cam.z=CB.z;cam.rot=CB.rot;cam.vig=ty==='face'?.6:ty==='low'?.45:.25;
  if(PUNCH){const k=PUNCH.k;cam.z=CB.z*(1+PUNCH.a*k);cam.x+=(PUNCH.x-cam.x)*.6*k;cam.y+=(PUNCH.y-cam.y)*.6*k;}
  const hw=120/cam.z,hh=67.5/cam.z;cam.x=Math.max(hw,Math.min(240-hw,cam.x));cam.y=Math.max(hh,Math.min(135-hh,cam.y));};
 /* knock-overs: a trash can or plant pot within reach of someone being knocked back or falling tips/smashes; EV knock [t,'knock',side,who,x] forces one */
 window.KNOCKCHK=function(t){if(typeof abKnock!=='function'||typeof items==='undefined'||!window.KB||typeof ents==='undefined')return;const KN=it=>!it.holder&&!it.knock&&(it.k==='trashcan'||it.k==='plant');
  EV.forEach(q=>{if(q[1]==='knock'&&!q._d&&t>=q[0]){q._d=1;let b=null,bd=1e9;items.forEach(it=>{if(!KN(it))return;const d=Math.abs(it.x-q[4]);if(d<bd){bd=d;b=it;}});if(b&&bd<30)abKnock(b,q[2]<0?-1:1);}});
  const near=(e,sd,rch=7)=>items.forEach(it=>{if(!KN(it))return;const o=itemCanvas(it.k,false),d=(it.x-e.x)*sd;if(d>-(o.w/2+7)&&d<o.w/2+rch)abKnock(it,sd);});   /* reach is longer on the side the body is going (a falling body is ~40 px long) */
  window.KB.forEach(k=>{if(t<k.t||t>k.t+.6)return;const e=ent(k.who);if(e&&!e.hidden)near(e,k.amt>0?1:-1);});
  ents.forEach(e=>{if(e.hidden)return;const L=S[e.id];if(!L)return;let r=null;L.forEach(q=>{if(q[0]<=t)r=q;});if(r&&r[1]==='m'&&/fall|knock|slam|trip/.test(r[2])&&t-r[0]>.25&&t-r[0]<(MOVES[r[2]]?MOVES[r[2]].d:1)+.2)near(e,-e.dir,34);});};
 window.STEP=function(){KNOCKCHK(T-MT0);if(PUNCH&&!PUNCH.hold){PUNCH.k*=.6;if(PUNCH.k<.02)PUNCH=null;}const t=T-MT0,r=SLOW&&t>=SLOW[0]&&t<SLOW[1]?SLOW[2]:1;window.__now+=r/30;if(CH.WEATHER){const tt=T-MT0;let w=null;CH.WEATHER.forEach(q=>{if(q[0]<=tt)w=q[1];});if(w&&w!==window.__w){window.__w=w;['rain','storm','snow','fog','leaves','flies','dusk','dawn','summer'].forEach(k=>FXS[k]=w[k]?1:0);if(!!w.night!==!!night){night=!!w.night;const keep=items;setBG();items=keep;}}}if(CH.RAINRAMP){const tt=T-MT0,P=CH.RAINRAMP;let k=P[0][1];for(let j=0;j<P.length;j++){if(tt>=P[j][0])k=P[j][1];if(j+1<P.length&&tt>=P[j][0]&&tt<P[j+1][0]){const q=(tt-P[j][0])/(P[j+1][0]-P[j][0]);k=P[j][1]+(P[j+1][1]-P[j][1])*q*q*(3-2*q);}}window.RAINK=k;}   /* weather timeline */
 ents.forEach(e=>{const tt=T-MT0;if(e.hideT==null&&CH.HIDE&&CH.HIDE[e.id]!=null)e.hideT=CH.HIDE[e.id];if(e.showT!=null||e.hideT!=null){e.hidden=(e.showT!=null&&tt<e.showT)||(e.hideT!=null&&tt>=e.hideT);e.alpha=Math.min(e.showT!=null?Math.min(1,(tt-e.showT)/.4):1,e.hideT!=null?Math.min(1,(e.hideT-tt)/.4):1);}if(CH.AWAY&&CH.AWAY[e.id]){if(CH.AWAY[e.id].some(w=>tt>=w[0]&&tt<w[1]))e.hidden=true;else if(e.hideT==null&&e.showT==null)e.hidden=false;}});   /* .4 s fade in after show, fade out before hide */window.__cb&&window.__cb();
  ents.forEach(e=>{e.hist=e.hist||[];if(e.dashing&&e.img)e.hist.push({img:e.img,x:e.x,y:e.y,dir:e.dir});else e.hist.shift();if(e.hist.length>4)e.hist.shift();});return T-MT0;};
 window.MT0=T;window.OUT=document.createElement('canvas');OUT.width=960;OUT.height=540;
 window.FX=[];window.W2O=(wx,wy)=>[((wx-cam.x)*cam.z+120)*4,((wy-cam.y)*cam.z+67.5)*4];
 window.drawOv=function(fz,fg,who){fz=fz==null?-1:fz;const c=OUT.getContext('2d'),t=T-MT0+(fz>0?fz/30*.4:0);c.imageSmoothingEnabled=false;c.drawImage(cv,0,0,960,540);
  // dash afterimages: earlier positions only (oldest faintest), then the fighter redrawn on top so the trail sits behind him
  ents.forEach(q=>{const H=(q.hist||[]).slice(0,-1).filter(h=>Math.abs(h.x-q.x)>3);if(!H.length)return;H.forEach((h,i)=>SIL(c,Object.assign({},q,h),'#9fc4ff',.15+.12*i));SIL(c,q,null,1);});
  FX.forEach(f=>{const d=t-f.t;const [x,y]=W2O(f.x,f.y);
   if(f.k==='clash'&&d<.3){c.strokeStyle='rgba(255,250,230,'+(1-d/.3)+')';c.lineWidth=4;for(let i=0;i<12;i++){const a=i/12*6.283,r1=8+d*220,r2=r1+26;c.beginPath();c.moveTo(x+Math.cos(a)*r1,y+Math.sin(a)*r1);c.lineTo(x+Math.cos(a)*r2,y+Math.sin(a)*r2);c.stroke();}c.beginPath();c.arc(x,y,10+d*170,0,6.283);c.stroke();}
   if(f.k==='hit'&&d<.2){const n=f.g>2?14:10,r1=6+d*(f.g>2?260:180),r2=r1+(f.g>2?30:20);c.strokeStyle='rgba(255,244,210,'+(1-d/.2)+')';c.lineWidth=f.g>2?5:3;for(let i=0;i<n;i++){const a=i/n*6.283+.2;c.beginPath();c.moveTo(x+Math.cos(a)*r1,y+Math.sin(a)*r1);c.lineTo(x+Math.cos(a)*r2,y+Math.sin(a)*r2);c.stroke();}}
   if(f.k==='block'&&d<.14){c.fillStyle='rgba(200,230,255,'+(1-d/.14)+')';for(let i=0;i<6;i++){const a=i/6*6.283;c.fillRect(Math.round(x+Math.cos(a)*(4+d*160)),Math.round(y+Math.sin(a)*(4+d*160)),6,6);}}
   if(f.k==='fall'&&d<.5){c.fillStyle='rgba(220,210,190,'+(.7*(1-d/.5))+')';for(let i=-4;i<=4;i++){const rr=6+d*60;c.fillRect(Math.round(x+i*rr*.9),Math.round(y-4-Math.abs(i)*2-d*30),8,8);}}
   if(f.k==='hit'&&f.g>2&&d<.25){const rr=8+d*150;c.strokeStyle='rgba(255,250,230,'+(1-d/.25)+')';c.lineWidth=3;c.beginPath();c.arc(x,y,rr,0,6.283);c.stroke();}
   if(f.k==='hit'&&f.g>=2&&d<.6){for(let i=0;i<(f.g>2?7:4);i++){const vx=f.dir*(90+i*37%80),vy=-120+i*53%90,px=x+vx*d*2.2,py=y+(vy*d+260*d*d)*2.2;c.fillStyle=i%2?'rgba(200,235,255,'+(1-d/.6)+')':'rgba(255,255,255,'+(1-d/.6)+')';c.fillRect(Math.round(px),Math.round(py),6,6);}}
   if(f.k==='hit'&&d>.02&&d<.45){const rc=ents.find(q=>q.id===f.rid);if(rc){const [fx,fy]=W2O(rc.x-f.dir*6,GY+rc.y);c.fillStyle='rgba(225,215,195,'+(.6*(1-d/.45))+')';for(let i=0;i<4;i++)c.fillRect(Math.round(fx-f.dir*(i*14+d*50)),Math.round(fy-6-i*3-d*25),8,8);}}});
  if(CAMTY==='face'&&CAMWHO&&fz<0){c.fillStyle='rgba(12,10,28,.62)';c.fillRect(0,0,960,540);SIL(c,CAMWHO,null,1);}
  // weight: white silhouette on whoever is hit (both on a clash)
  if(fz>=0&&who&&fz<(fg>2?3:2))ents.filter(q=>who==='both'||q.id===who).forEach(q=>SIL(c,q,'#fff',fz===0?.85:.5));
  // impact-frame sequence on hero hits: invert, black silhouettes on white, invert, flash
  if(fg>2&&(fz===0||fz===2)){c.globalCompositeOperation='difference';c.fillStyle='#fff';c.fillRect(0,0,960,540);c.globalCompositeOperation='source-over';}
  if(fg>2&&fz===1){c.fillStyle='#fff';c.fillRect(0,0,960,540);ents.forEach(q=>SIL(c,q,'#000',1));const f=FX[FX.length-1];if(f){const [x,y]=W2O(f.x,f.y);c.strokeStyle='#000';c.lineWidth=6;for(let i=0;i<16;i++){const a=i/16*6.283+.1,r1=14,r2=60+(i%3)*30;c.beginPath();c.moveTo(x+Math.cos(a)*r1,y+Math.sin(a)*r1);c.lineTo(x+Math.cos(a)*r2,y+Math.sin(a)*r2);c.stroke();}}}
  if(fg>2&&fz===3){c.fillStyle='rgba(255,255,255,.35)';c.fillRect(0,0,960,540);}
  const txt=(s,x,y,sz,col)=>{c.font='bold '+sz+'px monospace';c.textAlign='center';c.lineWidth=sz/4;c.strokeStyle='#000';c.strokeText(s,x,y);c.fillStyle=col;c.fillText(s,x,y);};
  if(t<1.8&&CARD.title){const a=Math.min(1,(1.8-t)/.4);c.globalAlpha=a;txt(CARD.title,480,58,22,'#ffd166');if(CARD.sub)txt(CARD.sub,480,84,14,'#ffffff');c.globalAlpha=1;}
  if(t>=DUR-1.5){const a=Math.min(1,(t-DUR+1.5)/.7);c.fillStyle='rgba(8,10,20,'+a+')';c.fillRect(0,0,960,540);if(t>=DUR-1.0&&CARD.win){txt('WINNER',500,315,26,'#ffd166');txt(CARD.win,500,350,20,'#ffffff');}}
  return OUT.toDataURL('image/jpeg',.92).split(',')[1];};
},[ADJ,DUR,CH]);}
(async()=>{const b=await chromium.launch();
 // dry runs: move each strike's attacker so the fist/foot tip sits 2 px inside the target's body or guard
 let ADJ={},CON=null,EVT=null;
 for(let it=0;it<8;it++){const p=await newPage(b);await setup(p,ADJ);
  while(await p.evaluate(()=>{const t=STEP();MEASURE();return t;})<DUR);
  EVT=await p.evaluate(()=>EV.map(e=>e[0]));CON=await p.evaluate(()=>CON.map(c=>({j:c.j,who:c.who,ri:c.ri,gap:c.gap,tp:c.tp,fx:c.fx,fy:c.fy,dir:c.dir})));await p.close();
  const err=c=>isFinite(c.gap)?c.gap+2:0,worst=Math.max(...CON.map(c=>Math.abs(err(c))));
  console.log('pass',it,'worst miss/overlap px',worst.toFixed(1),CON.map(c=>c.who[0]+c.ri+':'+c.gap.toFixed(1)).join(' '));
  if(worst<=1||it===7)break; // ship only measured positions
  // half steps, only on strikes still off: a full step overshoots when the fist row crosses from arm to body
  CON.forEach(c=>{if(Math.abs(err(c))<=1)return;const k=c.who+":"+c.ri;ADJ[k]=Math.max(-40,Math.min(40,(ADJ[k]||0)+.5*err(c)*c.dir));});}
 ADJ.__fx={};ADJ.__t={};CON.forEach(c=>{ADJ.__fx[c.j]=[c.fx,c.fy];if(Math.abs(c.tp-EVT[c.j])<.25)ADJ.__t[c.j]=c.tp;});
 const p=await newPage(b);await setup(p,ADJ);
 let out=0,slowLogged=false;const log=[];
 while(out<FRAMES){const st=await p.evaluate(()=>{const t=STEP();MEASURE();return t;});
  if(CH.SLOW&&!slowLogged&&st>=CH.SLOW[0]){slowLogged=true;log.push({t:out/30,k:'slow',g:0,who:'',fz:(CH.SLOW[1]-CH.SLOW[0])/CH.SLOW[2]});}
  const thn=await p.evaluate(()=>{const n=(window.THUNDER||[]).length;window.THUNDER=[];return n;});for(let q=0;q<thn;q++)log.push({t:out/30,k:'thunder',g:0,who:'',fz:0});const sfq=await p.evaluate(()=>{const n=window.SFXQ||[];window.SFXQ=[];return n;});sfq.forEach(k=>log.push({t:out/30,k,g:0,who:'',fz:0}));
  let fr=0;const fired=await p.evaluate(({st})=>{const o=[];EV.forEach((e,j)=>{if(!e.done&&(ADJ.__t[j]!=null?ADJ.__t[j]:e[0])<=st){e.done=1;const atk=ents.find(q=>q.id===e[3]),rcv=ents.find(q=>q.id!==e[3]);const m=ADJ.__fx[j];const x=m?m[0]:(e[1]==='fall'?rcv.x:rcv.x-atk.dir*7),y=m?m[1]:GY+rcv.y+e[4];if(['hit','block','clash','fall'].includes(e[1]))FX.push({k:e[1],g:e[2],t:st,x:x,y:y,dir:atk.dir,rid:rcv.id});o.push(e.slice(0,4).concat([rcv.id,e[5]]));}});
    ATK.forEach(a=>{if(!a.done&&a[0]<=st){a.done=1;o.push([a[0],'swish',a[1],a[2]]);}});return o;},{st});
  let fg=0,fw=null;fired.forEach(e=>{const z=FZ(e);if(z>fr){fr=z;fg=e[1]==='hit'?e[2]:0;fw=e[1]==='clash'?'both':e[4];}log.push({t:out/30,k:e[1],g:e[2],who:e[3],h:e[5],fz:z/30});});
  const pa=fg>2?.45:(fg===2||fw==='both')?.25:0,pt=fired.find(e=>e[1]==='hit'||e[1]==='clash');
  for(let r=0;r<=fr&&out<FRAMES;r++){const img=await p.evaluate(([r,fr,fg,fw,pa])=>{if(pa&&r>0){const f=FX[FX.length-1];PUNCH={x:f.x,y:f.y,a:pa,k:Math.min(1,r/2),hold:r<fr};window.__cb();}else if(PUNCH&&r===fr)PUNCH.hold=false;return drawOv(fr?r:-1,fg,fw);},[r,fr,fg,fw,pa]);fs.writeFileSync(`${DIR}/f${String(out).padStart(5,'0')}.jpg`,Buffer.from(img,'base64'));out++;}}
 const fin=await p.evaluate(()=>CON.map(c=>c.who[0]+c.ri+':'+(c.gap+2).toFixed(1)));console.log('final render, px off target per strike:',fin.join(' '));fs.writeFileSync('fight_events.json',JSON.stringify({frames:out,log,adj:ADJ}));console.log('frames',out,'dur',(out/30).toFixed(2));await b.close();})();
