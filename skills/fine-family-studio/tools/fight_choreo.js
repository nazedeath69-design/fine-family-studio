// Fight choreography written as exchanges. Contact times come from each move's hit key and speed,
// and the defender's reaction row (hurt / block / dodge / crouch / fall) is added automatically.
// Output for fight_cap.js: {S, MOOD, EV, SLOW}
//   S[id]: rows [t,'m',move,x,dir,spd] | [t,'go',x,dir,run] | [t,'dash',x,dir] | [t,'guard',x,dir] | [t,'idle',x,dir]
//   EV:    [t, hit|block|whiff|clash|fall, grade 1-3, attacker, height, 'launch'?]
//   SLOW:  [t0, t1, rate] slow-motion ramp in sim time
const D={parry:.5,weave:.55,catchp:1,caught:1,ballpass:.9,balltrap:1.9,phonecall:1.0,pickclue:1.6,hug:2.2,tiphat:1.1,punch:.55,cross:.6,uppercut:.7,haymaker:.75,kick:.75,highkick:.85,spinkick:1.0,swing:.8,block:.8,dodge:.9,hurt:.9,fall:1.2,getup:1.3,crouch:1.0,victory:1.5,dive:1.2,roll:.8,tackle:.9,flykick:1.0,sweep:.8,knee:.6,elbow:.55,headbutt:.7,backflip:1.0,slide:1.0,grab:1.2,thrown:1.2,tacklefall:1.4,tackled:1.0,wallkick:1.2,
  takeoff:1.0,hover:1.0,flydash:1.0,land:1.0,laser:1.4,blast:1.3,powerup:1.6,teleport:.8,blinkbehind:.8,shield:1.4,groundpound:1.2,
  telekinesis:2.0,firebreath:1.6,icebreath:1.6,clones:1.6,beam:2.4,beamwin:2.4,beamlose:2.4,tklift:2.4,levitated:2.4,strugglewin:3.6,strugglelose:3.6,hotfoot:1.2,extinguish:2.0,slip:1.4,hoseup:1.2,hosespray:3.0,liftcarry:1.4,liftedup:1.4,carrywalk:3.0,carried:3.0,snowthrow:1.8,snowhit:.9,stumble:1.5,click:1.4,snap:1.2,tieshoe:3.6,startle:.9,ladderpick:.8,laddercarry:1.8,ladderraise:.6,ladderup:3.0,ladderlook:1.6,ladderdown:2.4,stretcherlift:1.2,pushwalk:1.6,ongurney:1.2,gurneyroll:8.0,cuffed:.8,cuffwalk:8.0,cuff:1.0,cheer:1.0,clap:.6,micask:1.6,michold:2.0,tvcam:1.0,interview:3.0,wave:1.2,handshake:1.4,highfive:.9,point:1.0,nod:.8,shrug:1.2};
// where a move leaves the body (px along facing) and whether it ends facing the other way; the next row starts there
const END={flydash:90,teleport:50,blinkbehind:80,dive:62,roll:28,tackle:26,flykick:26,elbow:4,headbutt:5,backflip:-18,slide:32,tacklefall:24,wallkick:-26,hotfoot:12,carrywalk:90,laddercarry:48,pushwalk:44,stumble:10,startle:-4},FLIP={grab:1,wallkick:1,blinkbehind:1};
const HK={punch:.4,cross:.45,uppercut:.5,haymaker:.5,kick:.45,highkick:.48,spinkick:.58,swing:.48,tackle:.5,flykick:.52,sweep:.45,knee:.45,elbow:.45,headbutt:.5,grab:.3,tacklefall:.43,wallkick:.6}; // contact fraction of each strike
const HT={punch:-32,cross:-32,uppercut:-40,haymaker:-30,kick:-24,highkick:-34,spinkick:-30,swing:-24,tackle:-26,flykick:-30,sweep:-4,knee:-22,elbow:-34,headbutt:-40,grab:-32,tacklefall:-26,wallkick:-30};
function Choreo(start){
  const S={ins:[],vil:[]},MOOD={ins:[],vil:[]},EV=[],X={...start.x},DIR={ins:1,vil:-1,...(start.dir||{})},o={S,MOOD,EV,SLOW:null,SPRINK:[],EXTRA:[],RAIN:[],TRUCK:null,GEYSER:[],AMB:null,COP:null,NEWS:null,CONFETTI:[],CLUE:null,PIGEONS:[],WEATHER:[],LAMPS:null,GURNEY:null,LADDER:null,HIDE:{}};
  const other=id=>id==='ins'?'vil':'ins';
  o.go=(id,t,x,run)=>{X[id]=x;S[id].push([t,'go',x,DIR[id],run?1:0]);return o;};
  o.dash=(id,t,x)=>{X[id]=x;S[id].push([t,'dash',x,DIR[id]]);return o;};
  o.guard=(id,t)=>{S[id].push([t,'guard',X[id],DIR[id]]);return o;};
  o.turn=(id,t)=>{DIR[id]*=-1;S[id].push([t,'guard',X[id],DIR[id]]);return o;};
  o.sit=(id,t,x)=>{X[id]=x;S[id].push([t,'sit',x,DIR[id]]);return o;};
  o.knock=(t,x,side=1)=>{EV.push([t,'knock',side,'ins',x]);return o;};   // tip the nearest trash can / smash the nearest plant pot at x
  // shop doors: walk to the door at world x dx and go in (hidden while inside); come back out later with exitDoor. Returns the time inside / outside.
  o.AWAY={};o.enterDoor=(id,t,dx)=>{const ts=+(t+Math.abs(X[id]-dx)/40+.5).toFixed(3);o.go(id,t,dx);S[id].push([ts,'enter',dx,DIR[id]]);EV.push([+(ts+.4).toFixed(3),'shopbell',1,id,0]);X[id]=dx;(o.AWAY[id]=o.AWAY[id]||[]).push([+(ts+2).toFixed(3),999]);return +(ts+2).toFixed(3);};
  o.exitDoor=(id,t,dx)=>{const w=(o.AWAY[id]||[]).find(q=>q[1]===999);if(w)w[1]=+(t+.45).toFixed(3);S[id].push([t,'exit',dx,DIR[id]]);EV.push([+(t+.25).toFixed(3),'shopbell',1,id,0]);X[id]=dx;S[id].push([+(t+2).toFixed(3),'idle',dx,DIR[id]]);return +(t+2).toFixed(3);};
  // shot list for staged scenes (steady-camera rules): shot(t,type,opts). Types: wide {x}, two {a,b}, push {who|x, z0,z1,d, from} (slow push-in, continuous, not a cut),
  // face/floor/hero {who}. A cut less than 10 s after the previous cut is reported (push does not count as a cut).
  o.CAM=[];o.shot=(t,ty,op={})=>{const lc=[...o.CAM].reverse().find(q=>q[1]!=='push');if(ty!=='push'&&lc&&t-lc[0]<10&&!op.ok)console.error('camera: cut at '+t+' only '+(t-lc[0]).toFixed(1)+' s after the last one (min 10)');o.CAM.push([t,ty,op]);return o;};
  // wind gust at t blowing toward dir: a newspaper tumbles across, leaves skitter (with leaves/storm weather), a gust sound plays
  o.GUSTS=[];o.gust=(t,dir=1)=>{o.GUSTS.push({t,dir});EV.push([t,'gust',1,'ins',0]);return o;};
  // background traffic: cars pass on the far lane every ~`every` s between t0 and t1 (alternating direction, varied colour and speed), skipping
  // times when a staged vehicle is arriving/leaving; each pass gets a soft engine sound. Pass TRAFFIC:C.TRAFFIC.
  o.TRAFFIC=[];o.traffic=(t0,t1,{every=9}={})=>{const cols=['#3a6ea5','#b23a3a','#e0b13a','#4f8a4b','#d7d7d2','#5b4a8a','#2b2b2f'];let t=t0,i=0;
   const busy=x=>[o.TRUCK,o.AMB,o.COP,o.NEWS].some(v=>v&&((x>v.t-2&&x<v.t+(v.d||2.5)+1)||(v.t2!=null&&x>v.t2-2&&x<v.t2+4)));
   while(t<t1){if(!busy(t)){const dir=i%2?-1:1;o.TRAFFIC.push({t:+t.toFixed(2),dir,c:cols[(i*3)%cols.length],v:60+((i*37)%30)});EV.push([+(t+1.6).toFixed(2),'engine',1,'ins',0,'car']);}t+=every*(.75+((i*53)%50)/100);i++;}return o;};
  // a flock of birds crosses the sky above the rooftops at t (dir 1 = left to right, n birds). Pass FLOCKS:C.FLOCKS.
  o.FLOCKS=[];o.birds=(t,dir=1,n=7)=>{o.FLOCKS.push({t,dir,n});return o;};
  // cyclist NPC: rides from x0 to x1 starting at t (55 px/s), rings the bell as they pass mid-screen, then is hidden. Pass RIDERS:C.RIDERS.
  o.RIDERS=[];o.cyclist=(id,t,x0,x1,{mood='happy',v=55}={})=>{const dir=x1>x0?1:-1;o.add(id,x0,dir,mood,{show:t});o.RIDERS.push({id,x:x0});S[id].push([t,'ride',x1,dir,v]);
   const tm=+(t+Math.abs(120-x0)/v).toFixed(2),te=+(t+Math.abs(x1-x0)/v).toFixed(2);EV.push([+(tm-.6).toFixed(2),'bell',1,id,0]);o.hide(id,te);return te;};
  // balloon seller holding n balloons; escape(t,i) lets balloon i float away (a small 'oh!' look up from the holder). Pass BALLOONS:C.BALLOONS.
  o.BALLOONS=[];o.balloons=(id,n=5)=>{o.BALLOONS.push({id,n,esc:[]});return o;};o.balloonEscape=(id,t,i=0)=>{const b=o.BALLOONS.find(q=>q.id===id);if(b)b.esc.push({t,i});o.look(t+.2,X[id]);EV.push([t,'balloon',0,id,0]);return o;};
  // phone call: (optional ring first) the phone comes up to the ear and id talks for dur seconds (blips), then hangs up (idle). Returns end time.
  o.phone=(id,t,dur=4,{ring=true}={})=>{if(ring)EV.push([+(t-1.4).toFixed(3),'ring',1,id,0]);o.move(id,t,'phonecall');EV.push([+(t+.9).toFixed(3),'talk',1,id,0,+(dur-1.3).toFixed(2)]);S[id].push([+(t+dur).toFixed(3),'idle',X[id],DIR[id]]);return +(t+dur).toFixed(3);};
  // buy a coffee: in through the cafe door (x 117 on the street), out again with a cup, which they then hold and sip while idle. Pass CUPS:C.CUPS.
  o.CUPS={};o.buyCoffee=(id,t,{door=117,inside=2.5}={})=>{const tin=o.enterDoor(id,t,door),tout=o.exitDoor(id,+(tin+inside).toFixed(3),door);o.CUPS[id]=+(tin+inside).toFixed(3);return tout;};
  // street grate at x in the pavement; steam rises from it at night / in snow (or always with {steam:1}). Pass GRATES:C.GRATES.
  o.GRATES=[];o.grate=(x,{steam=0}={})=>{o.GRATES.push({x,steam});return o;};
  // post a letter: walk to the post box at mx (a 'mailbox' prop), reach to the slot, the envelope slides in. Pass MAILPOST:C.MAILPOST.
  o.MAILPOST=[];o.postLetter=(id,t,mx)=>{const side=X[id]<mx?-1:1,sx=mx+side*17,tp=+(t+Math.abs(X[id]-sx)/40+.5).toFixed(3),tr=+(tp+.48*1.8).toFixed(3);o.go(id,t,sx);o.move(id,tp,'postletter');o.MAILPOST.push({t:tr,x:mx,y:-31,dir:-side});EV.push([tr,'mail',1,id,0]);return +(tp+1.8).toFixed(3);};
  // dog on a leash: C.dog(owner,{col}) then C.bark(owner,t); C.dogShake(owner,t) = wet coat, then a 1.3 s shake that sprays droplets. The dog trots ahead while the owner walks, idles beside, wags and sniffs. Pass DOGS:C.DOGS.
  o.DOGS=[];o.dog=(id,{col}={})=>{o.DOGS.push({owner:id,col,barks:[]});return o;};o.dogShake=(id,t)=>{const d=o.DOGS.find(q=>q.owner===id);if(d){(d.shakes=d.shakes||[]).push(t);EV.push([t,'dogshake',1,id,0]);}return o;};o.bark=(id,t)=>{const d=o.DOGS.find(q=>q.owner===id);if(d){d.barks.push(t);EV.push([t,'bark',1,id,0]);}return o;};
  // idle poses: lean on the shop wall, sit on the kerb (rows 'lean' / 'kerb'; walk there first with C.go)
  o.lean=(id,t,x)=>{X[id]=x;S[id].push([t,'lean',x,DIR[id]]);return o;};o.kerb=(id,t,x)=>{X[id]=x;S[id].push([t,'kerb',x,DIR[id]]);return o;};
  // a gust blows the hat off at t (dir +-1); it lands ~62 px downwind; back = when it is on the head again (e.g. after a go + pickclue-style dip). Pass HATS:C.HATS.
  // leaf whirl: C.leafWhirl(t,x,dir) - a gust spins fallen leaves up into a small spiral at x (round someone's feet), then drops them downwind
  o.leafWhirl=(t,x,dir=1)=>{o.GUSTS.push({t,dir,whirl:x});EV.push([t,'gust',1,'ins',0]);EV.push([+(t+.2).toFixed(3),'rustle',1,'ins',0]);return o;};
  o.HATS=[];o.hatBlow=(id,t,dir=1,back=null)=>{o.gust(t-.15,dir);o.HATS.push({who:id,t,dir,back});return +(X[id]+dir*62).toFixed(1);};
  // car horn at t: everyone not mid-move flinches (STARTLE) and turns toward x for 2.5 s
  o.XING=null;o.crossing=(x,green)=>{o.XING={x,green};green.forEach(g=>{for(let b=g[0];b<g[1]-.1;b+=.5)EV.push([+b.toFixed(3),'xbeep',1,'ins',0]);});return o;};
  // walk to the kerb at the crossing, wait for the walk light (look at the signal), then cross toward camera and leave the frame; returns the time they are gone
  o.cross=(id,t,tg,off=0)=>{const x=o.XING.x+off,tw=+(t+Math.abs(X[id]-x)/WS(id)+.4).toFixed(3);o.go(id,t,x);S[id].push([tw,'idle',x,DIR[id]]);EV.push([tw,'look',0,id,o.XING.x+17]);S[id].push([tg,'cross',x,DIR[id],'out']);o.hide(id,+(tg+2.7).toFixed(3));return +(tg+2.7).toFixed(3);};
  o.crossIn=(id,t,off=0)=>{const x=o.XING.x+off;X[id]=x;S[id].push([t,'cross',x,DIR[id],'in']);S[id].push([+(t+2.7).toFixed(3),'idle',x,DIR[id]]);return +(t+2.7).toFixed(3);};
  o.FEED=null;// feed pigeons: id sits at bx (bench) turned dir, tossing crumbs for d s; n extra pigeons fly in
  o.feedPigeons=(id,t,bx,dir,d=8,n=4)=>{X[id]=bx;DIR[id]=dir;S[id].push([t,'feed',bx,dir]);S[id].push([+(t+d).toFixed(3),'sit',bx,dir]);o.FEED={t,x:bx,dir,d,id};for(let i=0;i<n;i++)o.PIGEONS.push({x:bx+dir*(14+((i*37)%18)),at:+(t+1.2+i*.7).toFixed(3)});for(let k=0;k<d;k+=1.6)EV.push([+(t+k+.25).toFixed(3),'crumbs',1,id,0]);return o;};
  o.readPaper=(id,t,bx,d=10)=>{X[id]=bx;S[id].push([t,'read',bx,DIR[id]]);S[id].push([+(t+d).toFixed(3),'sit',bx,DIR[id]]);for(let k=4.3;k<d;k+=5)EV.push([+(t+k).toFixed(3),'page',1,id,0]);return o;};
  o.SWEEP=null;o.sweep=(id,t,x1)=>{const x0=X[id],d=x1>x0?1:-1;DIR[id]=d;S[id].push([t,'sweep',x0,d,x1]);o.SWEEP={t,id,x0:x0+d*12,x1,dir:d};const n=Math.ceil((Math.abs(x1-x0)-16)/6);for(let k=0;k<n;k++)EV.push([+(t+k*1.2+.2).toFixed(3),'sweep',1,id,0]);const te=+(t+n*1.2+.3).toFixed(3);X[id]=x1-d*16;return te;};
  // rain intensity keys [[t,k],...]: k .3 drizzle, 1 rain, 2 downpour (smoothstep between keys); needs a rain weather; export RAINRAMP:C.RAINRAMP
  o.RAINRAMP=null;o.rainRamp=(pts)=>{o.RAINRAMP=pts;pts.forEach(([t,k])=>EV.push([t,'rk',0,'ins',0,k]));return o;};
  // delivery rider: rides in, leans the bike by the kerb, carries the parcel to the door, sets it down, rings the bell (back view at the door), rides off and is hidden. Pass DELIV:C.DELIV, RIDERS:C.RIDERS
  o.DELIV=null;o.delivery=(id,t,x0,doorX,x1,v=55)=>{const d=doorX>x0?1:-1,bx=doorX-d*24;o.add(id,x0,d,'happy',{show:t});o.RIDERS.push({id,x:x0});S[id].push([t,'ride',bx,d,v]);X[id]=bx;
   const tA=+(t+Math.abs(bx-x0)/v+.3).toFixed(3);S[id].push([tA,'idle',bx+d*9,d]);X[id]=bx+d*9;o.go(id,+(tA+.5).toFixed(3),doorX);const ta=+(tA+.5+15/40+.4).toFixed(3);o.move(id,ta,'putdown');const tp=+(ta+.5).toFixed(3);
   S[id].push([+(ta+1.1).toFixed(3),'window',doorX,d]);EV.push([+(ta+1.4).toFixed(3),'doorbell',1,id,0]);const tb=+(ta+3.2).toFixed(3);o.go(id,tb,bx);const tr=+(tb+24/40+.6).toFixed(3);S[id].push([tr,'ride',x1,d,v]);o.hide(id,+(tr+Math.abs(x1-bx)/v).toFixed(3));
   o.DELIV={id,t1:tA,tm:ta,tp,x:doorX+d*9,dir:d};return tr;};
  // someone waves from the shop window nearest x for d s; optional street id looks at the window and waves back (move 'wave'). Pass WINWAVE:C.WINWAVE
  o.WINWAVE=[];o.winWave=(t,x,d=3,back=null,c)=>{o.WINWAVE.push({t,x,d,c});if(back){EV.push([+(t+.3).toFixed(3),'look',0,back,x]);o.move(back,+(t+.8).toFixed(3),'wave');}return o;};
  // get into a parked car at x (door sound, hidden at t+.75). Returns the time they are in.
  o.carIn=(id,t,x)=>{S[id].push([t,'carin',x,DIR[id]]);EV.push([+(t+.5).toFixed(3),'door',1,'ins',0]);o.hide(id,+(t+.75).toFixed(3));return +(t+.75).toFixed(3);};
  // two people walk together under one umbrella (a holds it, b tucked in 9 px behind on the same side of travel). Pass SHAREUMB:C.SHAREUMB
  o.SHAREUMB=[];o.shareUmb=(a,b,t,x1)=>{o.SHAREUMB.push({a,b});const d=x1>X[a]?1:-1;DIR[a]=d;DIR[b]=d;o.go(a,t,x1);o.go(b,t,x1-d*9);return +(t+Math.abs(x1-X[a])/40+.4).toFixed(3);};
  // officers board the police car after the prisoner is loaded at tl: c walks round to the front door, c2 (already heading to the rear door from tl-3.4) gets in the back. Returns the time both are in.
  o.copsBoard=(c,c2,tl)=>{const front=o.COP.x1+9*o.COP.dir,door=o.copDoor();o.go(c,+(tl+.2).toFixed(3),front);const t1=o.carIn(c,+(tl+.3+Math.abs(X[c]-front)/40+.4).toFixed(3),front);o.go(c2,+(tl-3.4).toFixed(3),door);const t2=o.carIn(c2,+(tl+.4).toFixed(3),door);return Math.max(t1,t2);};
  // hold the door: h walks to the side of the shop door at dx and holds it open; g walks up, nods thanks, goes in; h follows. Returns the time h is inside.
// meet: a and b walk toward each other, stop face to face (handshake 24 px apart, hug 13 px) and play the move together. Returns when it ends.
  o.meet=(a,b,t,kind='handshake')=>{const gap=kind==='hug'?13:24,mx=(X[a]+X[b])/2,sa=X[a]<X[b]?-1:1,xa=Math.round(mx+sa*gap/2),xb=Math.round(mx-sa*gap/2);
   const ta=+(t+Math.max(Math.abs(X[a]-xa)/WS(a),Math.abs(X[b]-xb)/WS(b))+.6).toFixed(3);o.go(a,t,xa);o.go(b,t,xb);X[a]=xa;X[b]=xb;DIR[a]=-sa;DIR[b]=sa;
   o.move(a,ta,kind);o.move(b,ta,kind);EV.push([+(ta+(kind==='hug'?.7:.5)).toFixed(3),kind==='hug'?'pat':'grip',1,a,0]);return +(ta+(kind==='hug'?2.3:1.5)).toFixed(3);};
  o.holdDoor=(h,g,t,dx)=>{const side=X[h]<dx?-1:1,hx=dx+side*13,ta=+(t+Math.abs(X[h]-hx)/WS(h)+.5).toFixed(3);o.go(h,t,hx);X[h]=hx;DIR[h]=-side;S[h].push([ta,'holddoor',hx,-side,dx]);
   const tg=+(ta+.4).toFixed(3),tn=+(tg+Math.abs(X[g]-dx)/WS(g)+.4).toFixed(3);o.go(g,tg,dx);X[g]=dx;EV.push([tn,'look',0,g,hx]);EV.push([tn,'look',0,h,dx]);o.move(g,tn,'nod');const te=+(tn+.9).toFixed(3);S[g].push([te,'enter',dx,DIR[g]]);(o.AWAY[g]=o.AWAY[g]||[]).push([+(te+2).toFixed(3),999]);EV.push([+(te+.4).toFixed(3),'shopbell',1,g,0]);
   const tw=+(te+1.6).toFixed(3),th=+(tw+Math.abs(hx-dx)/WS(h)+.3).toFixed(3);DIR[h]=Math.sign(dx-hx)||DIR[h];o.go(h,tw,dx);S[h].push([th,'enter',dx,DIR[h]]);EV.push([+(th+.4).toFixed(3),'shopbell',1,h,0]);(o.AWAY[h]=o.AWAY[h]||[]).push([+(th+2).toFixed(3),999]);X[h]=dx;return +(th+2).toFixed(3);};
  // shop door card: C.openSign(door 0..2, open at start?, [flip times]) - a hand behind the glass turns OPEN/SHUT; export OPENSIGN:C.OPENSIGN
  // park a car: C.parkCar(driverId,t,x,dir,col) - car rolls in from off screen over 3 s and stops at x; the driver (an extra added with C.add) climbs out at the front door, shuts it, steps clear, the car blinks locked. Export PARK:C.PARK. Returns the time the driver is free to walk.
  // busker: C.busker(id,t0,t1) plays guitar at X[id] facing DIR[id] (case in front); C.tip(id,t,busker) walks to the case, drops a coin, returns the time it's done. Export BUSK:C.BUSK,TIPS:C.TIPS.
  // snowball: C.snowball(a,b,t) - a scoops, packs and throws overhand (release at t+1.3), b takes it on the chest and laughs it off; export SNOWBALLS:C.SNOWBALLS. Returns the hit time.
  o.SNOWBALLS=[];o.snowball=(a,b,t)=>{o.move(a,t,'snowthrow');const rel=+(t+1.3).toFixed(3),d=+Math.min(.6,Math.max(.25,Math.abs(X[a]-X[b])/120)).toFixed(2),hit=+(rel+d).toFixed(3);o.SNOWBALLS.push({a,b,t:rel,d});o.move(b,hit,'snowhit');EV.push([rel,'sbthrow',1,a,0]);EV.push([hit,'snowhit',1,b,0]);return hit;};
  // stumble: C.stumble(id,t) - toe catches the kerb mid-walk, lurch forward, long catch step, recover, embarrassed hand to the back of the head (moves 10 px forward)
  o.stumble=(id,t)=>{o.move(id,t,'stumble');EV.push([+(t+.12).toFixed(3),'scuff',1,id,0]);EV.push([+(t+.4).toFixed(3),'scuff',1,id,0]);return +(t+1.5).toFixed(3);};
  // texting walker: C.textWalk(id,t,postX,x1) - walks head-down over the phone toward a lamp post, stops a hair short, startles back, then sidesteps round it (back lane) and carries on texting to x1. Returns arrival time.
  o.textWalk=(id,t,post,x1)=>{const d=x1>X[id]?1:-1,xs=post-d*7;S[id].push([t,'go',xs,d,0,{text:1}]);const ta=+(t+Math.abs(X[id]-xs)/28+.4).toFixed(3);X[id]=xs;DIR[id]=d;o.move(id,ta,'startle');EV.push([+(ta+.1).toFixed(3),'scuff',1,id,0]);const tb=+(ta+1.1).toFixed(3);S[id].push([tb,'go',x1,d,0,{text:1,avoid:post}]);const te=+(tb+Math.abs(X[id]-x1)/28+.4).toFixed(3);X[id]=x1;return te;};
  // window cleaner: C.cleanWindow(id,t,winX,dur) - walks to the window, back to camera, squeegees the soapy glass clean in an S-pattern; export WINCLEAN:C.WINCLEAN. Returns the end time.
  // reflection check: C.preen(id,t,winX) - walks to the shop window, checks themselves in the glass, straightens the hat, nods. Returns the end time.
  o.preen=(id,t,wx)=>{const ta=+(t+Math.abs(X[id]-wx)/WS(id)+.4).toFixed(3);o.go(id,t,wx);X[id]=wx;S[id].push([ta,'preen',wx,DIR[id],ta]);EV.push([+(ta+1.2).toFixed(3),'cloth',1,id,0]);S[id].push([+(ta+3.6).toFixed(3),'idle',wx,DIR[id]]);return +(ta+3.6).toFixed(3);};
  // hopscotch: C.hopscotch(id,t,x,dir) - chalk grid from x (dir +-1), id hops it up and back (0.5 s a cell, 16 hops); export HOPSCOTCH:C.HOPSCOTCH. Returns the end time.
  o.HOPSCOTCH=null;o.hopscotch=(id,t,x,dir=1)=>{o.HOPSCOTCH={x,dir};const sx=x-dir*5.6;const ta=+(t+Math.abs(X[id]-sx)/WS(id)).toFixed(3);if(Math.abs(X[id]-sx)>1)o.go(id,t,sx);X[id]=sx;DIR[id]=dir;S[id].push([ta,'hopscotch',x,dir,ta]);for(let k=0;k<16;k++)EV.push([+(ta+k*.5+.3).toFixed(3),'scuff',1,id,0]);S[id].push([+(ta+8.1).toFixed(3),'idle',sx,dir]);o.mood(id,ta+8.1,'happy');return +(ta+8.1).toFixed(3);};
  // cafe table: C.cafeSit(id,t,x,dir,dur) - walks to the bistro chair at x, sits facing dir with a small table in front, and every 6 s reaches for the cup, sips, sets it down with a clink; export CAFESET:C.CAFESET. Returns the time they stand.
  o.CAFESET=[];o.cafeSit=(id,t,x,dir=1,dur=12)=>{const ts=+(t+Math.abs(X[id]-x)/WS(id)+.5).toFixed(3);o.go(id,t,x);DIR[id]=dir;S[id].push([ts,'sit',x,dir,undefined,{cafe:1}]);o.CAFESET.push({id,x,dir});for(let k=0;k+3<dur;k+=6)EV.push([+(ts+1+k+2.9).toFixed(3),'clink',1,id,0]);S[id].push([+(ts+dur).toFixed(3),'idle',x,dir]);return +(ts+dur).toFixed(3);};
  // skateboarder: C.skate(id,t,x0,x1,{carve}) - shows at x0 on a board, pushes off, rolls to x1 (62 px/s), carves out round a pedestrian standing at carve; hides at the end if x1 is off screen. Returns the arrival time.
  o.skate=(id,t,x0,x1,{carve=null}={})=>{const dir=x1>x0?1:-1,dur=+(Math.abs(x1-x0)/62+.5).toFixed(3);X[id]=x1;DIR[id]=dir;S[id].push([t,'skate',x0,x1,dir,{t0:t,carve}]);EV.push([+(t+.1).toFixed(3),'skate',1,id,0,dur]);for(let k=0;k*1.5+.9<dur&&k<6;k++)EV.push([+(t+k*1.5+.45).toFixed(3),'scuff',1,id,0]);if(carve!=null){const tc=t+.45+Math.abs(carve-x0)/62;o.lane(id,tc-.9,-1,.7);o.lane(id,tc+.5,0,.8);EV.push([+(tc-.5).toFixed(3),'look',1,id,carve-dir*20]);EV.push([+(tc+.5).toFixed(3),'look',1,id,carve+dir*40]);}if(x1<-20||x1>260)o.hide(id,+(t+dur).toFixed(3));return +(t+dur).toFixed(3);};
  const WS=id=>id==='gra'?26:40;   // walk speed: Gramps walks with his cane at 26 px/s (fight_cap 'go')
  o.WINCLEAN=null;o.cleanWindow=(id,t,wx,dur=8)=>{const ta=+(t+Math.abs(X[id]-wx)/WS(id)+.5).toFixed(3);o.go(id,t,wx);X[id]=wx;S[id].push([ta,'squeegee',wx,DIR[id]]);o.WINCLEAN={x:wx,t0:+(ta+.4).toFixed(3),t1:+(ta+.4+dur).toFixed(3)};for(let k=0;k<dur;k+=1.1)EV.push([+(ta+.5+k).toFixed(3),'squeak',1,id,0]);S[id].push([+(ta+.6+dur).toFixed(3),'idle',wx,DIR[id]]);return +(ta+.6+dur).toFixed(3);};
  o.BUSK=null;o.TIPS=[];o.busker=(id,t0,t1)=>{o.BUSK={id,t0,t1};S[id].push([t0,'busk',X[id],DIR[id]]);S[id].push([t1,'idle',X[id],DIR[id]]);EV.push([t0,'guitar',1,id,0,+(t1-t0).toFixed(2)]);return o;};
  o.tip=(id,t,b)=>{const cx=X[b]+15*DIR[b],side=DIR[b],tx=cx+side*16,ta=+(t+Math.abs(X[id]-tx)/WS(id)+.5).toFixed(3);o.go(id,t,tx);X[id]=tx;DIR[id]=-side;S[id].push([ta,'tip',tx,-side]);o.TIPS.push({id,t:+(ta+.35).toFixed(3)});EV.push([+(ta+.9).toFixed(3),'coin',1,id,0]);return +(ta+1.1).toFixed(3);};
  o.PARK=[];o.parkCar=(id,t,x,dir=1,col)=>{const D=3,ta=+(t+D+.5).toFixed(3),dx=x+10*dir,q=o.EXTRA.find(e=>e.id===id);if(q){q.show=ta;q.x=dx;q.dir=-dir;}X[id]=dx;DIR[id]=dir;
   o.PARK.push({t,x0:dir>0?-45:285,x1:x,d:D,dir,col,door:[+(ta-.3).toFixed(3),+(ta+1.3).toFixed(3)],lock:+(ta+2.6).toFixed(3)});S[id].push([ta,'carout',dx,dir]);
   EV.push([+(ta-.1).toFixed(3),'door',1,id,0]);EV.push([+(ta+1.3).toFixed(3),'door',1,id,0]);EV.push([+(ta+2.6).toFixed(3),'carlock',1,id,0]);EV.push([t,'carroll',1,id,0]);
   S[id].push([+(ta+.8).toFixed(3),'go',dx+14*dir,dir]);X[id]=dx+14*dir;return +(ta+2.8).toFixed(3);};
  o.OPENSIGN=null;o.openSign=function(door,open0,flips){o.OPENSIGN={door:door,open0:open0?1:0,flips:flips||[]};(flips||[]).forEach(function(f){o.EV.push([f,'cardflip',1,'ins',0]);});return o;};
  o.SHUTTERS=[];o.shutter=function(n,t,down){o.SHUTTERS.push({n:n,t:t,down:down?1:0});o.EV.push([t,'shutter',1,'ins',0]);return o;};
  o.honk=(t,x=120)=>{EV.push([t,'horn',1,'ins',0]);EV.push([+(t+.05).toFixed(3),'look',0,'ins',x]);return o;};
  // window shopping: walk to window x, browse for dur s (back view), then turn and point at it; returns the end time
  o.windowShop=(id,t,x,dur=3)=>{const ts=+(t+Math.abs(X[id]-x)/40+.5).toFixed(3);o.go(id,t,x);S[id].push([ts,'window',x,DIR[id]]);o.move(id,+(ts+dur).toFixed(3),'point');S[id].push([+(ts+dur+1.4).toFixed(3),'idle',x,DIR[id]]);return +(ts+dur+1.4).toFixed(3);};
  // comic slip: a banana peel at x (walk lane); id walks onto it, slips (lands on the back), lies a beat, gets up. Returns the end time. Needs PROPS:C.PROPS.
  o.slipPeel=(id,t,x)=>{o.PROPS.push({k:'banana',x,y:0});const ts=+(t+Math.abs(X[id]-x)/40+.3).toFixed(3);o.go(id,t,x);o.move(id,ts,'slip');EV.push([ts,'slipfx',1,id,0]);o.mood(id,ts,'surprised');o.move(id,+(ts+1.4).toFixed(3),'getup');o.mood(id,+(ts+2.8).toFixed(3),'neutral');X[id]=+(x-9*DIR[id]).toFixed(1);S[id].push([+(ts+2.8).toFixed(3),'idle',X[id],DIR[id]]);return +(ts+2.8).toFixed(3);};
  // rolling ball: rolls from x0 to x1 at t (stops after ~|dx|/45 s); kid id runs after it and picks it up. Pass ROLLBALLS:C.ROLLBALLS. Returns the pick-up end time.
  o.ROLLBALLS=[];
  // pass and trap: C.passBall(a,b,t) - a side-foots the ball along the pavement to b, b stops it under the sole, then passes it back (ball eases to a stop at a's feet). a and b should face each other. Returns the end time.
  o.passBall=(a,b,t)=>{const da=X[b]>X[a]?1:-1,x0=X[a]+da*8,xb=X[b]-da*7,t1=+(t+.45).toFixed(3),d1=Math.max(.5,Math.abs(xb-x0)/55),tb=+(t1+d1-.12*1.9).toFixed(3),tp=+(tb+.74*1.9).toFixed(3);
   o.move(a,t,'ballpass');o.move(b,tb,'balltrap');EV.push([t1,'bounce',1,a,0]);EV.push([+(tb+.25).toFixed(3),'scuff',1,b,0]);EV.push([tp,'bounce',1,b,0]);
   o.ROLLBALLS.push({t:t1,x0,x1:xb,taken:tp,fast:1});o.ROLLBALLS.push({t:tp,x0:xb,x1:X[a]+da*9,fast:1});return +(tp+1.6).toFixed(3);};o.chaseBall=(id,t,x0,x1)=>{const d=Math.max(.8,Math.abs(x1-x0)/45),dir=x1>x0?1:-1,sx=x1-dir*10,tr=+(t+.4).toFixed(3),ta=+(Math.max(t+d,tr+Math.abs(X[id]-sx)/80+.3)).toFixed(3);EV.push([t,'bounce',1,id,0]);o.mood(id,t,'surprised');o.go(id,tr,sx,true);o.move(id,ta,'pickclue');o.mood(id,ta+.6,'happy');const b={t,x0,x1,taken:+(ta+.32*D.pickclue).toFixed(3)};o.ROLLBALLS.push(b);return +(ta+D.pickclue).toFixed(3);};
  // ice cream cart at vx (C.vendor(vx, sellerId)): customers ids queue to its right, the front one is served every 3 s (takeitem), walks off to exitX licking the cone; the rest shuffle forward. Pass VENDOR:C.VENDOR, CONES:C.CONES.
  o.VENDOR=null;o.CONES={};o.vendor=(vx,seller)=>{o.VENDOR={x:vx};if(seller){X[seller]=vx;S[seller].push([0,'idle',vx,1]);}return o;};
  o.iceCream=(ids,t,exitX=230)=>{const vx=o.VENDOR.x,slot=i=>vx+24+22*i;const arr=Math.max(...ids.map((id,i)=>Math.abs(X[id]-slot(i))/40+.6));ids.forEach((id,i)=>{o.go(id,t,slot(i));});let tt=t+arr;
   ids.forEach((id,i)=>{const ts=+(tt+3*i).toFixed(3);DIR[id]=-1;o.move(id,ts,'takeitem');o.CONES[id]=+(ts+.7).toFixed(3);o.mood(id,ts+.7,'happy');o.go(id,+(ts+1.3).toFixed(3),exitX+6*i);ids.slice(i+1).forEach((q,j)=>o.go(q,+(ts+1.4).toFixed(3),slot(j)));});return +(tt+3*ids.length).toFixed(3);};
  o.PROPS=[];o.prop=(k,x,y=-2)=>{o.PROPS.push({k,x,y});return o;};   // furniture sits on the back row (y -2) so people walk in front of it
  // walk to a bench seat (seat -11 = left half, +11 = right half) and sit; returns the time seated
  o.sitOn=(id,t,bx,{seat=-11}={})=>{const sx=bx+seat,ts=+(t+Math.abs(X[id]-sx)/40+.5).toFixed(3);o.go(id,t,sx);o.sit(id,ts,sx);return ts;};
  o.idle=(id,t)=>{S[id].push([t,'idle',X[id],DIR[id]]);return o;};
  o.move=(id,t,m,spd=1)=>{S[id].push([t,'m',m,X[id],DIR[id],spd]);X[id]+=(END[m]||0)*DIR[id];if(FLIP[m])DIR[id]*=-1;return o;};
  o.mood=(id,t,m)=>{MOOD[id].push([t,m]);return o;};
  // one exchange; returns the contact time
  // to: any receiver (default the 1v1 opponent); its id goes in EV[7] so knockback and hit FX land on it
  o.strike=(t0,a,m,{spd=1,res='hit',g=1,launch=false,rs=1.4,to=null}={})=>{
    const r=to||other(a),tc=+(t0+HK[m]*D[m]/spd).toFixed(3),n0=EV.length;o.move(a,t0,m,spd);
    if(res==='hit'){if(launch)o.move(r,tc,'fall',1);else o.move(r,tc,'hurt',rs);EV.push([tc,'hit',g,a,HT[m]].concat(launch?['launch']:[]));}
    else if(res==='block'){o.move(r,+(tc-.46*D.block/rs).toFixed(3),'block',rs);EV.push([tc,'block',g,a,HT[m]]);}
    else if(res==='dodge'){o.move(r,+(tc-.25*D.dodge).toFixed(3),'dodge',1);EV.push([tc,'whiff',g,a,HT[m]]);}
    else if(res==='parry'){o.move(r,+(tc-.15).toFixed(3),'parry',1);EV.push([tc,'block',1,a,HT[m],'nokb']);}   // forearm knocks the strike off line: attacker is left open
    else if(res==='weave'){o.move(r,+(tc-.19).toFixed(3),'weave',1);EV.push([tc,'whiff',g,a,HT[m]]);}   // bob and weave under it
    else if(res==='catch'){o.move(r,+(tc-.3).toFixed(3),'catchp',1);o.move(a,tc,'caught',1);EV.push([tc,'catch',1,a,HT[m]]);}   // palm meets the fist and holds it ~0.6 s: follow with a throw or a counter
    else if(res==='duck'){o.move(r,+(tc-.25).toFixed(3),'crouch',1.3);EV.push([tc,'whiff',g,a,HT[m]]);}
    if(to)EV.slice(n0).forEach(e=>{while(e.length<7)e.push(null);e[7]=to;});
    return tc;};
  // both throw the same strike and the fists meet
  // R12 trade: a fast exchange, blows alternating on the fight score's beat (contact to contact = gap); rows [attacker,move,res,g]
  o.trade=(tc0,rows,{gap=.418,spd=1.3}={})=>rows.map(([a,m,res='hit',g=1,to=null],i)=>o.strike(+(tc0+i*gap-HK[m]*D[m]/spd).toFixed(3),a,m,{res,g,spd,to}));   // row[4] 'to': the receiver when it is not ins/vil
  o.clash=(t,m,spd=1.3)=>{const t0=+(t-HK[m]*D[m]/spd).toFixed(3);o.move('ins',t0,m,spd);o.move('vil',t0,m,spd);EV.push([t,'clash',2,'ins',HT[m]]);return o;};
  // two-body moves. Each adds the receiver's rows (reaction, get up, turn) and returns the next free time.
  const rise=(r,t,shift,turn)=>{X[r]+=shift*DIR[r];o.move(r,t,'getup',1);if(turn)DIR[r]*=-1;const te=+(t+D.getup).toFixed(3);o.guard(r,te);return te;};
  // grab, lift over the head, slam behind; thrower turns round. Start with the rows ~39 px apart (bodies ~46 px: the grip is at the head).
  // The receiver lands ~72 px past where they stood, so leave room behind the thrower.
  o.grabThrow=(t0,a,{getup=true,lie=.5}={})=>{const r=other(a),tg=+(t0+HK.grab*D.grab).toFixed(3),ts=+(t0+.78*D.grab).toFixed(3);
    o.move(a,t0,'grab',1);o.move(r,t0,'thrown',1);EV.push([tg,'hit',1,a,HT.grab,'nokb']);EV.push([ts,'fall',3,a,0,'slam']);
    const te=+(t0+D.grab).toFixed(3);o.guard(a,te);return getup?rise(r,+(te+lie).toFixed(3),108,true):te;};
  // driving tackle that takes both fighters to the floor; attacker pushes up and hops back. Start ~50 px apart (a running tackle).
  o.tackleFall=(t0,a,{getup=true,lie=.4}={})=>{const r=other(a),tc=+(t0+HK.tacklefall*D.tacklefall).toFixed(3);
    o.move(a,t0,'tacklefall',1);o.move(r,tc,'tackled',1);EV.push([tc,'hit',3,a,HT.tacklefall,'nokb']);EV.push([+(tc+.6*D.tackled).toFixed(3),'fall',2,a,0,'slam']);
    o.guard(a,+(t0+D.tacklefall).toFixed(3));const te=+(tc+D.tackled).toFixed(3);return getup?rise(r,+(te+lie).toFixed(3),-16,false):te;};
  // run at a wall behind you (attacker must face AWAY from the receiver, ~12 px from the wall), kick off it, fly back with a kick
  // knocked flying: dist px in the attacker's facing, an arc air px high over dur s, a 'fall' slam on landing; crash:{y,big} leaves a crater and
  // debris on the wall at the landing spot (y = height above the street, negative). getup: seconds lying before rising. Returns {tc,land}.
  o.FLY=[];o.CRASH=[];o.knockFly=(t0,a,m,{dist=80,air=24,dur=.75,spd=1,g=3,crash=null,getup=null}={})=>{const r=other(a),tc=+(t0+HK[m]*D[m]/spd).toFixed(3),dir=DIR[a],x0=X[r],x1=x0+dir*dist,land=+(tc+dur).toFixed(3);
    o.move(a,t0,m,spd);S[r].push([tc,'m','fall',x0,DIR[r],1]);X[r]=x1;o.FLY.push({who:r,t0:tc,t1:land,x0,x1,air});EV.push([tc,'hit',g,a,HT[m],'nokb']);EV.push([land,'fall',3,a,0,'slam']);
    if(crash)o.CRASH.push({t:land,x:x1+dir*6,y:crash.y||-22,big:crash.big?1:0});if(getup!=null)rise(r,+(land+getup).toFixed(3),0,false);return {tc,land};};
  // knocked into a building and through its wall: the body flies to the frontage at bx (bw x bh px), the wall breaks where it hits (physics
  // destruction: cells, support, falling chunks, rubble; power ~1 normal, 2 huge). Pass SMASH:C.SMASH. Returns {tc,land}.
  // wreck: who casts a gauntlet bolt at a building (x, y above the street); the wall breaks there (SMASH) and the street starts burning (RUIN).
  // No whole-building collapse: keep power <= 1.2 so it is a hole and falling masonry, not a fallen building.
  o.KBLAST=[];o.RUIN=null;o.wreck=(who,t0,{x,y=-60,w=26,h=null,power=1,dir=1,lv=2,c}={})=>{cast(who,t0,.5);const hit=+(t0+.12).toFixed(3);o.KBLAST.push({who,t0,t1:+(t0+.45).toFixed(3),x,y});
    o.SMASH.push({t:hit,x,w,h:h||Math.min(118,-y+14),ix:x,iy:y,dir,power,c});if(!o.RUIN)o.RUIN={t:hit,lv:1};else if(o.RUIN.lv<lv){o.RUIN.lv=lv;o.RUIN.t2=hit;}return hit;};
  o.SMASH=[];o.throwInto=(t0,a,m,{bx,bw=44,bh=66,power=1.3,air=16,dur=.55,getup=null,c,iy=-16}={})=>{const dir=DIR[a],r=other(a),dist=Math.max(20,(bx-X[r])*dir);
    const f=o.knockFly(t0,a,m,{dist,air,dur,getup});o.SMASH.push({t:+(f.land-.06).toFixed(3),x:bx,w:bw,h:bh,ix:bx-dir*bw*.2,iy,dir,power,c});return f;};
  // a building comes down: x centre, w, h px, starting at t (cracks 0.6 s, then sinks in slices over ~2 s, dust cloud, rubble). Pass COLLAPSE:C.COLLAPSE.
  o.COLLAPSE=[];o.collapse=(t,x,w=40,h=60,c)=>{o.COLLAPSE.push({t,x,w,h,c});return o;};
  // cooking at a stove: who stirs a pan (hold k 'pan') facing dir from t0 to t1, with a toss every ~4 s and steam. Pass COOK:C.COOK.
  o.COOK=[];o.cook=(id,t0,t1,dir=-1)=>{o.COOK.push({who:id,t0,t1,dir});(o.HOLDS=o.HOLDS||[]).push({who:id,k:'pan',t0,t1});return o;};
  o.wallKick=(t0,a,opts={})=>{DIR[a]*=-1;return o.strike(t0,a,'wallkick',opts);};
  // ---- abilities (ranged: no contact solving; the page draws beams/shots and stops them at the foe or their shield) ----
  // res: 'hit' (hurt, or fall with launch) | 'shield' (receiver raises an energy shield in time: a block)
  const ranged=(tc,a,g,res,launch,rs=1.2,to=null)=>{const r=to||other(a),n0=EV.length;const fin=()=>{if(to)EV.slice(n0).forEach(e=>{while(e.length<7)e.push(null);e[7]=to;});return tc;};
    if(res==='adapt'){o.RINGS.push({who:r,t:tc,small:1});EV.push([tc,'adapted',g,a,0]);return tc;}   // adapted: the shot breaks on him, no reaction
    if(res==='dodge'||res==='flip'){const m=res==='flip'?'backflip':'dodge';o.move(r,+(tc-(res==='flip'?.45:.25)*D[m]).toFixed(3),m,1);EV.push([tc,'whiff',g,a,0]);return fin();}   // R12: side-step a shot, or backflip over a shockwave
    if(res==='shield'){o.move(r,+(tc-.3*D.shield).toFixed(3),'shield',1);EV.push([tc,'block',g,a,HT.punch,null,'ranged']);}
    else{o.move(r,tc,launch?'fall':'hurt',launch?1:rs);EV.push([tc,'hit',g,a,HT.punch,launch?'launch':null,'ranged']);}return fin();};
  const gap=(a,to)=>Math.abs(X[to||other(a)]-X[a]);
  o.laser=(t0,a,{g=2,res='hit',launch=false,to=null,air=false}={})=>{o.move(a,t0,air?'airlaser':'laser',1);   /* air: fired from a hover (after C.fly takeoff; page move airlaser) */EV.push([+(t0+.35*D.laser).toFixed(3),'zap',g,a,0]);return ranged(+(t0+.36*D.laser).toFixed(3),a,g,res,launch,1.2,to);};
  o.blast=(t0,a,{g=3,res='hit',launch=true,to=null}={})=>{o.move(a,t0,'blast',1);EV.push([+(t0+.15*D.blast).toFixed(3),'charge',1,a,0]);EV.push([+(t0+.62*D.blast).toFixed(3),'zap',1,a,0]);
    const tc=+(t0+.62*D.blast+Math.max(0,gap(a,to)-28)/(170/(.38*D.blast))).toFixed(3);return ranged(tc,a,g,res,launch,1.2,to);};
  o.groundPound=(t0,a,{g=3,reach=75,res='hit',to=null}={})=>{o.move(a,t0,'groundpound',1);const ts=+(t0+.58*D.groundpound).toFixed(3);EV.push([ts,'fall',3,a,0,'slam']);
    const d=gap(a,to);return d<=reach?ranged(+(ts+Math.max(0,d-8)/(70/(.37*D.groundpound))).toFixed(3),a,g,res,true,1.2,to):ts;};
  // telekinesis: a crate rises ~30 px in front of the attacker and is hurled (~280 px/s); keep the foe >50 px away
  o.telekinesis=(t0,a,{g=3,res='hit',launch=false}={})=>{o.move(a,t0,'telekinesis',1);EV.push([+(t0+.15*D.telekinesis).toFixed(3),'charge',1,a,0]);EV.push([+(t0+.7*D.telekinesis).toFixed(3),'whoosh',1,a,0]);
    return ranged(+(t0+.7*D.telekinesis+Math.max(0,gap(a)-37)/283).toFixed(3),a,g,res,launch);};
  // fire or ice breath: a cone up to ~110 px; the receiver flinches longer (slow hurt)
  o.breath=(t0,a,{ice=false,g=2,res='hit'}={})=>{const m=ice?'icebreath':'firebreath';o.move(a,t0,m,1);EV.push([+(t0+.32*D[m]).toFixed(3),ice?'ice':'fire',g,a,0]);return ranged(+(t0+.35*D[m]).toFixed(3),a,g,res,false,.8);};
  // two clones split off and rush the foe, then vanish on impact
  o.clones=(t0,a,{g=3,launch=true}={})=>{o.move(a,t0,'clones',1);EV.push([+(t0+.1*D.clones).toFixed(3),'tp',1,a,0]);EV.push([+(t0+.6*D.clones).toFixed(3),'whoosh',1,a,0]);return ranged(+(t0+.85*D.clones).toFixed(3),a,g,'hit',launch);};
  // two-handed energy beam; on its own it hits the foe
  o.beam=(t0,a,{g=3,res='hit',launch=true}={})=>{o.move(a,t0,'beam',1);EV.push([+(t0+.1*D.beam).toFixed(3),'charge',1,a,0]);EV.push([+(t0+.35*D.beam).toFixed(3),'zap',g,a,0]);return ranged(+(t0+.36*D.beam).toFixed(3),a,g,res,launch);};
  // telekinetic lift: the receiver floats up in the attacker's glow, struggles, and is slammed down (then gets up)
  o.tkLift=(t0,a,{g=3,getup=true,lie=.4}={})=>{const r=other(a),ts=+(t0+.78*D.tklift).toFixed(3);o.move(a,t0,'tklift',1);o.move(r,t0,'levitated',1);
    EV.push([+(t0+.15*D.tklift).toFixed(3),'charge',1,a,0]);EV.push([ts,'hit',g,a,0,'nokb','ranged']);EV.push([ts,'fall',3,a,0,'slam']);
    o.guard(a,+(t0+D.tklift).toFixed(3));if(!getup)return ts;const tg=+(t0+D.tklift+lie).toFixed(3);o.move(r,tg,'getup',1);o.guard(r,+(tg+D.getup).toFixed(3));return +(tg+D.getup).toFixed(3);};
  // beam clash: both fire, the beams meet and struggle, then the winner's beam pushes through and launches the loser
  // {slow:true}: a 3.6 s struggle (the meeting point swings both ways) and slow motion through the final push
  o.beamClash=(t0,win,{g=3,slow=false}={})=>{const lose=other(win);
    if(slow){const L=D.strugglewin;o.move(win,t0,'strugglewin',1);o.move(lose,t0,'strugglelose',1);EV.push([+(t0+.07*L).toFixed(3),'charge',1,win,0]);
      EV.push([+(t0+.23*L).toFixed(3),'zap',2,win,0]);EV.push([+(t0+.23*L).toFixed(3),'beamclash',2,win,0,null,'ranged']);[.38,.52,.66].forEach(k=>EV.push([+(t0+k*L).toFixed(3),'charge',1,win,0]));
      o.SLOW=[+(t0+.68*L).toFixed(3),+(t0+.86*L).toFixed(3),.35];return ranged(+(t0+.85*L).toFixed(3),win,g,'hit',true);}
    o.move(win,t0,'beamwin',1);o.move(lose,t0,'beamlose',1);
    EV.push([+(t0+.1*D.beam).toFixed(3),'charge',1,win,0]);EV.push([+(t0+.35*D.beam).toFixed(3),'zap',2,win,0]);EV.push([+(t0+.35*D.beam).toFixed(3),'beamclash',2,win,0,null,'ranged']);
    EV.push([+(t0+.6*D.beam).toFixed(3),'charge',1,win,0]);return ranged(+(t0+.85*D.beam).toFixed(3),win,g,'hit',true);};
  o.fly=(id,t,m)=>{o.move(id,t,m,1);if(m==='takeoff'||m==='flydash'||m==='teleport'||m==='blinkbehind'||m==='powerup')EV.push([+(t+.4*D[m]).toFixed(3),m==='powerup'?'charge':m==='teleport'||m==='blinkbehind'?'tp':'whoosh',1,id,0]);
    if(m==='land')EV.push([+(t+.5*D.land).toFixed(3),'fall',2,id,0,'slam']);return +(t+D[m]).toFixed(3);};
  // on fire: hops forward out of the flames patting them out (a light hit, no knockback). The page also sets anyone touching a burning prop
  // alight for 3 s, and a burning prop thrown by telekinesis (it takes the nearest real prop, burning ones first) sets the foe alight.
  o.burn=(id,t,{g=1}={})=>{o.move(id,t,'hotfoot',1);EV.push([t,'fire',1,other(id),0]);EV.push([+(t+.1).toFixed(3),'hit',g,other(id),-20,'nokb','ranged']);return +(t+D.hotfoot).toFixed(3);};
  // fire extinguisher: a water cone ~110 px from the hand (not stopped by the foe) puts out burning props and fighters, with steam.
  // res 'hit': the foe sputters (hurt, no knockback); 'none': no reaction (e.g. the foe is lying down)
  o.extinguish=(t0,a,{res='hit'}={})=>{const r=other(a),L=D.extinguish,tc=+(t0+.3*L).toFixed(3);o.move(a,t0,'extinguish',1);EV.push([+(t0+.25*L).toFixed(3),'water',1,a,0]);EV.push([+(t0+.35*L).toFixed(3),'steam',1,a,0]);
    if(res==='hit'){o.move(r,tc,'hurt',.8);EV.push([tc,'hit',1,a,HT.punch,'nokb','ranged']);}return +(t0+L).toFixed(3);};
  // slip on a puddle (extinguisher water lands ~55-115 px in front of the sprayer; sprinklers wet +-30 px): feet fly out, lands on the back.
  // Put it where the fighter is moving through the puddle; then o.move(id,t,'getup') as after a fall.
  o.slip=(id,t)=>{o.move(id,t,'slip',1);EV.push([+(t+.05).toFixed(3),'steam',1,id,0]);EV.push([+(t+.32*D.slip).toFixed(3),'fall',2,other(id),0,'slam']);return +(t+D.slip).toFixed(3);};
  // sprinkler on the shop front at x, with a fire alarm bell 18 px to its right ringing from t-.5 ({alarm:false} for none): sprays down for d s from t, puts out fire and fighters within 30 px and leaves a puddle. Export SPRINK:C.SPRINK.
  o.sprinkler=(t,x,d=6,{alarm=true}={})=>{o.SPRINK.push({x,t,d,alarm});if(alarm)EV.push([+(t-.5).toFixed(3),'alarm',1,'ins',0,+(d+.5).toFixed(2)]);EV.push([t,'water',1,'ins',0]);EV.push([+(t+.4).toFixed(3),'steam',1,'ins',0]);EV.push([+(t+2.5).toFixed(3),'water',1,'ins',0]);return o;};
  // extra people (NPCs such as the firefighters 'fir' and 'fi2'): o.add(id,x,dir) then drive them with go/guard/idle/move. Export EXTRA:C.EXTRA.
  // depth lanes: C.lane(id,t,lane,dur) moves someone to the back row (-1), main row (0) or front row (+1) over dur s (best while walking); export LANES:C.LANES
  o.LANES=[];o.lane=(id,t,l,dur=.6)=>{o.LANES.push([+(+t).toFixed(3),id,l,dur]);return o;};
  // One Turn pocket watch. click: lift the watch, CLICK at t+.7 (gold ring, back:true = the tick mark runs backwards), lower it; returns the CLICK time.
  // insert(t0,t1,{click,after,s0,rain}): full-frame 4x watch-face shot; the second hand ticks forward each second, then 'after' (+1/-1) per second after the CLICK.
  // Export RINGS:C.RINGS, INSERTS:C.INSERTS, WATCH:1 (watch on its chain at Fine's vest).
  o.RINGS=[];o.INSERTS=[];
  // Keepers (kp1..kp4: o.add them first). beam: teal lantern cone from t0 to t1 (sweep: radians of slow sweep). scrap: the Keeper falls apart into brass pieces at t.
  // sky(x,y,t0,{w,h,dir,t1}): crack opens over 1.2 s, 10 light steps fold down after it (t1: reverse). descend(id,t0,t1): walk down the steps (hidden until t0 via SHOW).
  // Export KBEAM:C.KBEAM, SCRAP:C.SCRAP, SNAPHIDE:C.SNAPHIDE, SKYCRACK:C.SKYCRACK, STAIRWALK:C.STAIRWALK, SHOW:C.SHOW, HIDE:C.HIDE.
  // Krell's visor: scan(who,tgt,t,{dur,jam:[t0,t1]}) scan line sweeps the target over .6 s, then a HUD (static while jammed); proj(who,t0,t1) projects his dying world.
  // cores([[t,0xhex],...]) gauntlet core timeline (first entry = start colour; each later one = 2 s white swap glow centred on t).
  // bell(t,x,y): BONG + a sound ring; flash(id,t): camera raised (move 'snap'), white strobe at t+.6. Export VSCAN, VPROJ, KCORES, BELLRING, FLASHES.
  o.VSCAN=[];o.VPROJ=[];o.KCORES=null;o.BELLRING=[];o.FLASHES=[];
  o.scan=(who,tgt,t,{dur=3,jam=null}={})=>{o.VSCAN.push({who,tgt,t,dur,jam});EV.push([t,'scan',1,who,0]);EV.push([+(t+.6).toFixed(3),'ping',1,who,0]);if(jam)EV.push([jam[0],'jam',1,who,0,+(jam[1]-jam[0]).toFixed(2)]);return o;};
  o.proj=(who,t0,t1)=>{o.VPROJ.push({who,t0,t1});EV.push([t0,'proj',1,who,0,+(t1-t0).toFixed(2)]);return o;};
  o.cores=(L)=>{o.KCORES=L;L.slice(1).forEach(q=>EV.push([+(q[0]-1).toFixed(3),'kswap',1,'vil',0]));return o;};
  o.KBOLT=[];o.KGRAV=[];o.KFUSED=[];o.KFLOAT=[];o.LIFT=[];
  const cast=(who,t0,dur)=>{const L=Math.max(1.2,dur/.55+.15);o.move(who,+(t0-.3*L).toFixed(3),'gcast',1.2/L);};   // the thrust lands on t0, the palm holds through the effect
  o.bolt=(who,tgt,t0,dur=.6,{adapt=false}={})=>{cast(who,t0,dur);o.KBOLT.push({who,tgt,t0,t1:+(t0+dur).toFixed(3),adapt});EV.push([t0,'kbolt',adapt?1:3,who,0,dur]);return +(t0+.05).toFixed(3);};   // lightning: returns the hit time
  o.grav=(who,tgt,t0,{dur=1.2,adapt=false}={})=>{cast(who,t0,.5);o.KGRAV.push({who,tgt,t0,t1:+(t0+dur).toFixed(3),adapt});EV.push([t0,'kgrav',adapt?1:3,who,0]);return +(t0+.35).toFixed(3);};    // gravity wave: returns the arrival time
  o.fused=(who,tgt,t0,dur=1.6,{adapt=false}={})=>{cast(who,t0,dur);o.KFUSED.push({who,tgt,t0,t1:+(t0+dur).toFixed(3),adapt});EV.push([t0,'kfused',adapt?1:3,who,0,dur]);return +(t0+.12).toFixed(3);};
  o.lift=(id,keys,{bob=true,glow=true,by=null}={})=>{if(by)cast(by,keys[0][0],keys[keys.length-1][0]-keys[0][0]);o.LIFT.push({who:id,keys,bob});if(glow)o.KFLOAT.push({who:id,t0:keys[0][0],t1:keys[keys.length-1][0]+1.5});EV.push([keys[0][0],'kfloat',1,id,0]);return o;};
  o.bell=(t,x,y)=>{o.BELLRING.push({x,y,t});EV.push([t,'bell',3,'ins',0]);return o;};
  o.flash=(id,t)=>{o.move(id,t,'snap',1);const tf=+(t+.5*1.2).toFixed(3);o.FLASHES.push(tf);EV.push([tf,'flash',2,id,0]);return tf;};
  o.KBEAM=[];o.SCRAP=[];o.SKYCRACK=null;o.STAIRWALK=[];o.SHOW={};o.HIDE={};
  o.beam=(id,t0,t1,{len=80,sweep=.15}={})=>{o.KBEAM.push({who:id,t0,t1,len,sweep});EV.push([t0,'lantern',1,id,0]);return o;};
  o.SNAPHIDE={};o.scrap=(id,t)=>{o.SCRAP.push({who:id,t});o.HIDE[id]=+(t+.03).toFixed(3);o.SNAPHIDE[id]=1;EV.push([t,'scrap',2,id,0]);return o;};
  o.sky=(x,y,t0,{w=60,h=26,dir=-1,t1=null}={})=>{o.SKYCRACK={x,y,w,h,t0,t1,dir};EV.push([t0,'skycrack',1,'ins',0]);EV.push([+(t0+1.2).toFixed(3),'stairs',1,'ins',0]);return o;};
  o.descend=(id,t0,t1)=>{const q=o.SKYCRACK,x0=q.x,x1=q.x+q.dir*90+q.dir*10;o.SHOW[id]=t0;EV.push([t0,'appear',0,id,0]);o.STAIRWALK.push({who:id,t0,t1,x0,x1});X[id]=x1;DIR[id]=q.dir;S[id].push([t0,'idle',x0,q.dir]);S[id].push([+(t1+.05).toFixed(3),'idle',x1,q.dir]);
    for(let k=0;k<10;k++)EV.push([+(t0+(t1-t0)*(k+.5)/10).toFixed(3),'step',1,id,0]);return o;};
  o.click=(id,t,{back=true}={})=>{o.move(id,t,'click',1);const tc=+(t+.5*D.click).toFixed(3);o.RINGS.push({who:id,t:tc,back});EV.push([tc,'wclick',1,id,0]);return tc;};
  o.insert=(t0,t1,{click=null,after=-1,s0=20,rain=false}={})=>{const ticks=[];for(let x=t0+.4;x<t1;x+=1){if(click!=null&&x>click-.2)break;ticks.push([+x.toFixed(3),1]);}
    if(click!=null){EV.push([click,'wclick',1,'ins',0]);for(let x=click+.6;x<t1;x+=1)ticks.push([+x.toFixed(3),after]);}
    ticks.forEach(k=>EV.push([k[0],'wtick',1,'ins',0]));o.INSERTS.push({t0,t1,click,ticks,s0,rain});return o;};
  o.add=(id,x,dir,mood='neutral',{show=null,lane=0}={})=>{S[id]=[];MOOD[id]=[];X[id]=x;DIR[id]=dir;o.EXTRA.push({id,x,dir,mood,show});if(lane)o.LANES.push([0,id,lane,.01]);S[id].push([0,'idle',x,dir]);return o;};
  // firefighter at a hydrant (a 'hydrant' prop within ~70 px): crouch and couple the hose, then spray a long arcing stream (~115 px) for d s.
  // The stream puts out props and fighters and leaves a puddle ~80-125 px ahead. hit: ids knocked back a step and sputtering (hurt rows).
  o.hoseUp=(id,t)=>{o.move(id,t,'hoseup',1);return +(t+D.hoseup).toFixed(3);};
  o.hose=(id,t,d=3,{hit=[]}={})=>{o.move(id,t,'hosespray',D.hosespray/d);EV.push([+(t+.1).toFixed(3),'hose',1,id,0,+d.toFixed(2)]);EV.push([+(t+.6).toFixed(3),'steam',1,id,0]);
    hit.forEach(r=>{for(let k=.45;k<d-.4;k+=1.0)o.move(r,+(t+k).toFixed(3),'hurt',.9);});return +(t+d).toFixed(3);};
  // rain from t0 to t1: puts fires out in ~2.5 s, stops props catching, puddles form. Export RAIN:C.RAIN.
  o.rain=(t0,t1)=>{o.RAIN.push([t0,t1]);EV.push([t0,'rain',1,'ins',0,+(t1-t0).toFixed(2)]);return o;};
  // fire truck: drives from x0 to x1 (centre) over d s from t, siren from t-.8, red/blue lights flashing from t to t+lights s.
  // Firefighters can appear at its door when it stops: o.add(id,x,dir,mood,{show:t+d}). Export TRUCK:C.TRUCK.
  o.truck=(t,x0,x1,{d=2.5,dir=-1,lights=12}={})=>{o.TRUCK={t,x0,x1,d,dir,lights:[t,t+lights]};o.look(t+d*.6,x1);EV.push([+(t-.8).toFixed(3),'siren',1,'ins',0]);return +(t+d).toFixed(3);};
  // burst hydrant: the cap flies off and a water column shoots up at x for d s; douses within ~25 px, leaves a puddle. Export GEYSER:C.GEYSER.
  o.burst=(t,x,d=5)=>{o.GEYSER.push({t,x,d});o.look(t,x);EV.push([t,'burst',1,'ins',0]);EV.push([t,'hose',1,'ins',0,+d.toFixed(2)]);return o;};
  // fireman's carry: r must be lying after a fall. carrySpot(r) is where the carrier stands (over the body's middle); kb: knockback the
  // lying body still carries (a launch pushes ~12 px away from the attacker; default assumes that). The carrier lifts at t (1.4 s),
  // turns to dirW and walks 90 px (3 s) with r over the shoulder - off screen if the truck is that way. Returns the end time.
  const KB0=r=>-12*DIR[r];
  o.carrySpot=(r,{kb=KB0(r)}={})=>X[r]+kb-38*DIR[r];
  o.carry=(c,r,t,{dirW=1,kb=KB0(r)}={})=>{const cx=o.carrySpot(r,{kb}),dr=DIR[r];X[c]=cx;S[c].push([t,'m','liftcarry',cx,DIR[c],1]);S[r].push([t,'m','liftedup',X[r],dr,1]);EV.push([t,'carried',0,r,0]);
    const t1=+(t+D.liftcarry).toFixed(3);DIR[c]=dirW;DIR[r]=dirW;S[c].push([t1,'m','carrywalk',cx,dirW,1]);S[r].push([t1,'m','carried',cx-kb,dirW,1]);X[c]=cx+90*dirW;X[r]=X[c];return +(t1+D.carrywalk).toFixed(3);};
  // ambulance: drives from x0 to x1 over d s from t (siren at t-.8), lights flash; the side door (x = o.ambDoor()) opens at t+d+.4.
  // o.ambLeave(t,x2,{d}) closes the door at t-.4 and drives off to x2 with the siren. Export AMB:C.AMB.
  o.ambulance=(t,x0,x1,{d=2.6,dir=-1}={})=>{o.AMB={t,x0,x1,d,dir,lights:[t,999],door:[+(t+d+.4).toFixed(3),999]};o.look(t+d*.6,x1);EV.push([+(t-.8).toFixed(3),'siren',1,'ins',0]);return +(t+d+.4).toFixed(3);};
  o.ambDoor=()=>o.AMB.x1+10*o.AMB.dir;
  o.ambLeave=(t,x2,{d=3.2}={})=>{Object.assign(o.AMB,{t2:t,x2,d2:d});o.AMB.door[1]=+(t-.4).toFixed(3);EV.push([+(t-.4).toFixed(3),'door',1,'ins',0]);EV.push([t,'siren',1,'ins',0]);return +(t+d).toFixed(3);};
  o.hide=(id,t)=>{const q=o.EXTRA.find(e=>e.id===id);if(q)q.hide=t;else o.HIDE[id]=t;return o;};
  // stretcher rescue: r lying after a fall (dir DIR[r]); medic m pushes the empty stretcher from the ambulance door to r, the two
  // medics lift r onto it, then m2 pushes it back to the door; r and the stretcher are loaded (hidden) and the medics climb in.
  // Body middle of a lying fighter = X[r]-50*DIR[r] (feet sit 12 px back, the body reaches 76 px behind them). Returns the load time.
  o.stretcher=(m,m2,r,t,{gap=26}={})=>{const dr=DIR[r],bc=X[r]-50*dr,door=o.ambDoor(),sg=Math.sign(door-bc),dist=Math.abs(door-bc);
    DIR[m2]=sg;o.go(m2,+(t+.3).toFixed(3),bc-sg*34);const n=Math.max(1,Math.round(dist/44)),tp=D.pushwalk*dist/(44*n);
    DIR[m]=-sg;X[m]=door+sg*gap;S[m].push([t,'idle',X[m],DIR[m]]);for(let i=0;i<n;i++){S[m].push([+(t+i*tp).toFixed(3),'m','pushwalk',X[m],DIR[m],D.pushwalk/tp]);X[m]-=sg*dist/n;}
    const t1=+(t+n*tp).toFixed(3),g=[[t,door],[t1,bc]];
    o.go(m,t1+.1,bc+sg*(gap+12));const tl=+(t1+1.4).toFixed(3);DIR[m]=-sg;S[m].push([tl,'m','stretcherlift',X[m],DIR[m],1]);
    S[m2].push([tl,'m','stretcherlift',X[m2],DIR[m2],1]);S[r].push([tl,'m','ongurney',X[r],dr,1]);
    const t2=+(tl+D.stretcherlift+.1).toFixed(3),roll=+(dist/27.5).toFixed(3);   // gurneyroll runs 220 px in 8 s (27.5 px/s); r is loaded before it ends
    S[r].push([t2,'m','gurneyroll',X[r],dr,1]);const nb=Math.max(1,Math.round(dist/44));for(let i=0;i<nb;i++){S[m2].push([+(t2+i*roll/nb).toFixed(3),'m','pushwalk',X[m2],DIR[m2],D.pushwalk*nb/roll]);X[m2]+=DIR[m2]*44;}
    o.go(m,t2+.2,door+sg*14);g.push([t2,bc],[+(t2+roll).toFixed(3),door]);const tLoad=+(t2+roll+.05).toFixed(3);
    o.GURNEY={k:g,t0:t,tLoad};o.hide(r,tLoad);EV.push([tLoad,'door',1,'ins',0]);return tLoad;};
  // ground ladder off the fire truck: f takes it from the roof at t, carries it 48 px (facing its current dir), raises it at x,
  // climbs 40 px, waves 'all clear' (look s) and climbs back down. Export LADDER:C.LADDER. Returns the time f is back on the ground.
  o.ladder=(f,t,{look=1.6,len=100}={})=>{o.move(f,t,'ladderpick');const tc=+(t+D.ladderpick).toFixed(3);o.move(f,tc,'laddercarry');const tr=+(tc+D.laddercarry).toFixed(3);
    o.LADDER={id:f,tPick:+(t+.4).toFixed(3),tRaise:+(tr+.1).toFixed(3),x:X[f],len};o.move(f,tr,'ladderraise');EV.push([+(tr+.5).toFixed(3),'clank',1,f,0]);
    let u=+(tr+D.ladderraise+.1).toFixed(3);o.move(f,u,'ladderup');u=+(u+D.ladderup).toFixed(3);o.move(f,u,'ladderlook',D.ladderlook/look);u=+(u+look).toFixed(3);o.move(f,u,'ladderdown');u=+(u+D.ladderdown).toFixed(3);DIR[f]*=-1;o.idle(f,+(u+.1).toFixed(3));return u;};
  // police car: like the ambulance - drives in (siren at t-.8, red/blue bar), rear door opens at the returned time, at o.copDoor().
  o.police=(t,x0,x1,{d=2.4,dir=-1}={})=>{o.COP={t,x0,x1,d,dir,lights:[t,999],door:[+(t+d+.4).toFixed(3),999]};o.look(t+d*.6,x1);EV.push([+(t-.8).toFixed(3),'siren',1,'ins',0]);return +(t+d+.4).toFixed(3);};
  o.copDoor=()=>o.COP.x1-7*o.COP.dir;
  o.copLeave=(t,x2,{d=3.0}={})=>{Object.assign(o.COP,{t2:t,x2,d2:d});o.COP.door[1]=+(t-.4).toFixed(3);EV.push([+(t-.4).toFixed(3),'door',1,'ins',0]);EV.push([t,'siren',1,'ins',0]);return +(t+d).toFixed(3);};
  // stand up from lying (getup ends 9 px back from the lying spot). Returns the end time.
  o.standUp=(r,t)=>{o.move(r,t,'getup');X[r]-=9*DIR[r];return +(t+D.getup).toFixed(3);};
  // handcuffs: c stands right behind r (o.go(c,..,X[r]-16*DIR[r]) first) and faces the same way; c reaches in, r's hands go behind the back
  // and the cuffs click shut (cuffs.wav). r keeps the cuffed pose. Returns the end time.
  o.arrest=(c,r,t)=>{DIR[c]=DIR[r];S[c].push([t,'m','cuff',X[c],DIR[c],1]);S[r].push([+(t+.2).toFixed(3),'m','cuffed',X[r],DIR[r],1]);EV.push([+(t+.2+.62*D.cuffed).toFixed(3),'cuffs',1,c,0]);return +(t+D.cuff).toFixed(3);};
  // perp walk: cuffed r walks (25 px/s) to the police car's rear door and is put in (hidden); c goes ahead to hold the door. Returns the load time.
  o.perpWalk=(c,r,t)=>{const door=o.copDoor(),sg=Math.sign(door-X[r]),dist=Math.abs(door-X[r]);DIR[r]=sg;o.go(c,t,door+sg*16);S[r].push([+(t+.3).toFixed(3),'m','cuffwalk',X[r],sg,1]);
    const tl=+(t+.3+dist/25).toFixed(3);X[r]=door;S[r].push([tl,'carin',door,sg]);o.hide(r,+(tl+.75).toFixed(3));EV.push([+(tl+.5).toFixed(3),'door',1,'ins',0]);return +(tl+.75).toFixed(3);};
  // cheering crowd: each id alternates cheer / clap from t0 to t1 (staggered so they never move in unison), then idles. Crowd sound for the run.
  o.crowd=(ids,t0,t1)=>{ids.forEach((id,i)=>{let t=+(t0+i*.17).toFixed(3),k=i;while(t<t1-.6){const m=k%3===2?'clap':'cheer';S[id].push([t,'m',m,X[id],DIR[id],1]);t=+(t+D[m]).toFixed(3);k++;}o.idle(id,t);});
    EV.push([t0,'cheer',1,'ins',0,+(t1-t0+.6).toFixed(2)]);return o;};
  o.fallen=(id,t)=>EV.push([t,'fall',3,other(id),0]);
  // TV news van: drives in like the other vehicles (no siren), its satellite dish rises after it parks. Export NEWS:C.NEWS.
  o.newsVan=(t,x0,x1,{d=2.4,dir=-1}={})=>{o.NEWS={t,x0,x1,d,dir,dish:+(t+d+.3).toFixed(3)};o.look(t+d*.6,x1);EV.push([t,'engine',1,'ins',0]);return +(t+d).toFixed(3);};
  // interview: reporter rp asks into the mic (ask s), then holds it out to subject sb, who answers (answer s, talking mouth + gestures);
  // camera operator cw films with the shoulder camera (REC light) from t-1 to the end. Stand rp ~22 px from sb, facing sb. Returns the end time.
  o.interview=(rp,cw,sb,t,{ask=1.6,answer=3}={})=>{S[cw].push([+(t-1).toFixed(3),'m','tvcam',X[cw],DIR[cw],1]);S[rp].push([t,'m','micask',X[rp],DIR[rp],D.micask/ask]);
    const t1=+(t+ask).toFixed(3);S[rp].push([t1,'m','michold',X[rp],DIR[rp],1]);S[sb].push([+(t1+.4).toFixed(3),'m','interview',X[sb],DIR[sb],D.interview/answer]);
    EV.push([t,'talk',1,rp,0,ask]);EV.push([+(t1+.4).toFixed(3),'talk',1,sb,0,answer]);const te=+(t1+.4+answer).toFixed(3);S[cw].push([te+.6,'m','tvcam',X[cw],DIR[cw],1]);S[rp].push([+(te+.5).toFixed(3),'idle',X[rp],DIR[rp]]);return te;};
  // confetti cannon at x: ~n pieces burst up, flutter down and settle on the street (popper.wav). Export CONFETTI:C.CONFETTI.
  o.confetti=(t,x,{n=60}={})=>{o.CONFETTI.push({t,x,n});o.look(t,x);EV.push([t,'pop',1,'ins',0]);return o;};
  // end hook: an open handcuff skids back into frame from x0 and stops at x1 (clank). Export CLUE:C.CLUE.
  // walk to the dropped clue, crouch, take it (it vanishes from the ground at the grab) and hold it up to look at it
  o.pickClue=(id,t)=>{const c=o.CLUE,sx=c.x1+4-14*DIR[id];const tp=+(t+Math.abs(X[id]-sx)/40+.5).toFixed(3);o.go(id,t,sx);o.move(id,tp,'pickclue');c.taken=+(tp+.32*D.pickclue).toFixed(3);return +(tp+D.pickclue).toFixed(3);};
  o.clue=(t,x0,x1)=>{o.CLUE={t,x0,x1};o.look(t+.6,x1);EV.push([+(t+.9).toFixed(3),'clank',1,'ins',0]);return +(t+1).toFixed(3);};
  // attention: idle bystanders turn to face x for ~2.5 s from t (sirens, arrivals, bursts, confetti, clues). Helpers call it.
  o.look=(t,x)=>{EV.push([+t.toFixed(3),'look',0,'ins',x]);return o;};
  // pigeons pecking at these x: they scatter when someone moves close or a vehicle passes, and land again later. Export PIGEONS:C.PIGEONS.
  o.pigeons=(...xs)=>{o.PIGEONS.push(...xs);return o;};
  // weather timeline: from t the sky is w = {rain,storm,snow,fog,leaves,flies,night,dusk,dawn} (missing = off). Storm needs rain; its lightning
  // logs thunder for the audio. Export WEATHER:C.WEATHER. (Rain that should put fires out: use o.rain instead.)
  o.weather=(t,w)=>{o.WEATHER.push([t,w]);if(o._rv&&!w.rain){o._rv[5]=+(t-o._rv[0]).toFixed(2);o._rv=null;}if(w.rain&&!o._rv){o._rv=[t,'rain',1,'ins',0,60];EV.push(o._rv);}return o;};
  // street lamps at these x (posts always; they light up at night / storm / fog). Export LAMPS:C.LAMPS.
  o.lamps=(...xs)=>{o.LAMPS=xs;return o;};
  // greetings between two people facing each other: 'handshake' (stand ~36 px apart) or 'highfive' (~38 px, clap at the touch).
  // Turns them to face each other. Single gestures: o.move(id,t,'wave'|'point'|'nod'|'shrug').
  // greet kinds: handshake (~36 px apart), highfive (~38), hug (~24, back pats), tiphat (a tips the hat, b nods; any distance)
  o.greet=(a,b,t,kind='handshake')=>{DIR[a]=X[b]>X[a]?1:-1;DIR[b]=-DIR[a];if(kind==='tiphat'){o.move(a,t,'tiphat');o.move(b,+(t+.3).toFixed(3),'nod');return +(t+D.tiphat).toFixed(3);}if(kind==='hug')EV.push([+(t+.45*D.hug).toFixed(3),'pat',1,a,0]);o.move(a,t,kind);o.move(b,t,kind);if(kind==='highfive')EV.push([+(t+.45*D.highfive).toFixed(3),'highfive',1,a,0]);return +(t+D[kind]).toFixed(3);};
  o.X=X;o.DIR=DIR;   // live positions and facings, for staging (e.g. stand behind someone)
  return o;}

// ---- 30 s fast fight: Inspector Fine vs Warden Tock ----
const C=Choreo({x:{ins:62,vil:198}});
C.mood('ins',0,'angry').mood('vil',0,'angry');
// active opening: both dash in, fists collide
C.dash('ins',0,96).dash('vil',0,136).clash(.78,'cross');
C.strike(1.35,'vil','haymaker',{spd:1.2,res:'duck',g:2});            // Fine ducks the big swing...
C.strike(1.95,'ins','uppercut',{spd:1.4,g:2});                       // ...and rises out of the crouch
C.mood('vil',2.2,'surprised').mood('vil',2.9,'angry');
[[2.5,'punch','block'],[2.75,'cross','block'],[3.0,'punch','hit'],[3.25,'cross','hit']]                    // flurry breaks the guard
  .forEach(([t,m,res])=>C.strike(t,'ins',m,{spd:1.8,res,g:1,rs:1.6}));
C.strike(3.55,'ins','kick',{spd:1.3,g:2});
// reversal: Tock eats the kick and fires back
C.guard('ins',4.1).dash('vil',4.0,128).strike(4.3,'vil','highkick',{spd:1.2,res:'block',g:1});
C.strike(4.95,'vil','spinkick',{spd:1.1,g:2});C.mood('ins',5.5,'scared').mood('ins',6.1,'angry');
C.strike(5.9,'vil','haymaker',{spd:1.2,res:'dodge',g:2});
C.dash('ins',6.55,112);
[[6.8,'punch'],[7.0,'cross'],[7.2,'punch'],[7.4,'cross']].forEach(([t,m],i)=>C.strike(t,'ins',m,{spd:2.0,g:i===3?2:1,rs:1.6}));
// hero hit 1: Tock's haymaker launches Fine
C.dash('vil',7.95,138);
C.strike(8.4,'vil','haymaker',{spd:1.0,g:3,launch:true});C.mood('ins',8.78,'sad');
C.fallen('ins',9.3);C.move('ins',10.2,'getup');C.mood('ins',10.8,'angry');
C.dash('vil',11.4,104);C.strike(11.85,'vil','kick',{spd:1.3,res:'dodge',g:2});
C.go('ins',12.25,80);C.strike(12.4,'ins','highkick',{spd:1.3,g:2});
C.go('vil',12.8,108);C.clash(13.31,'haymaker',1.2);
C.dash('ins',13.75,92);C.strike(14.0,'ins','uppercut',{spd:1.4,g:3});   // hero hit 2
C.mood('vil',14.25,'surprised').mood('vil',14.9,'angry');
C.strike(15.0,'vil','swing',{spd:1.1,res:'duck',g:2});
// rush: guard breaks, slow-mo ramp, finisher launches Tock
[[15.6,'punch','block',1],[15.8,'cross','block',1],[16.0,'punch','hit',1],[16.2,'cross','hit',1],[16.4,'punch','hit',1],[16.6,'cross','hit',2]]
  .forEach(([t,m,res,g])=>C.strike(t,'ins',m,{spd:2.2,res,g,rs:1.8}));
C.SLOW=[17.25,17.76,.3];
C.strike(17.2,'ins','spinkick',{spd:1.0,g:3,launch:true});C.mood('vil',17.78,'sad');  // hero hit 3
C.fallen('vil',18.3);C.mood('ins',18.6,'happy');
C.move('ins',19.3,'victory');C.move('ins',20.9,'victory');C.move('vil',21.0,'getup');C.mood('vil',21.6,'scared');
C.go('vil',22.4,320,1);C.move('ins',22.6,'victory');C.idle('ins',24.2);
// camera shot list [t, type, opts]: wide | two | track (z, lead toward the pressure, tilt) | face (cut-in on `who`) | floor (ground-level on `who`) | hero (low framing on `who`)
// a new shot is a cut; `ease:true` glides into it instead. Medium/heavy hits and clashes also punch in on the contact point during the hit-stop.
C.CAM=[[0,'wide'],[.55,'two'],[1.25,'track',{z:1.6,lead:8}],
  [4.0,'track',{z:1.7,lead:-10,tilt:.05}],                 // Tock's comeback: tilt toward his power
  [6.45,'track',{z:2.0,lead:8}],                           // Fine's flurry, tight
  [8.15,'face',{who:'vil'}],[8.55,'two',{z:1.5}],[8.9,'wide',{z:1.1}],[9.35,'floor',{who:'ins'}],   // cut-in, hero hit 1, launch, Fine on the floor
  [10.9,'track',{z:1.6,lead:-6}],[13.0,'two',{z:1.7}],
  [13.65,'two',{z:1.7}],[13.93,'face',{who:'ins'}],[14.13,'track',{z:1.8,lead:8}],   // cut-in after the dash lands, during the wind-up
                                         // cut-in, hero hit 2
  [15.5,'track',{z:2.0,lead:8,tilt:-.04}],                 // the rush: tilt toward Fine
  [17.2,'face',{who:'ins',z:2.6,ease:true}],[17.76,'two',{z:1.6}],[17.95,'wide',{z:1.1}],[18.4,'floor',{who:'vil'}],  // slow-mo push-in, finisher, launch, Tock down
  [19.2,'hero',{who:'ins'}],[24.0,'wide',{ease:true}]];
// every fighter needs a row at t=0 and rows in time order
['ins','vil'].forEach(id=>C.S[id].sort((a,b)=>a[0]-b[0]));
C.EV.sort((a,b)=>a[0]-b[0]);
module.exports={Choreo,D,HK,HT,start:{ins:62,vil:198},S:C.S,MOOD:C.MOOD,EV:C.EV,SLOW:C.SLOW,CAM:C.CAM};
