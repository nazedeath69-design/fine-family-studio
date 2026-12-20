// Scene helpers for "One Turn" Part 1: each scene file is a fight_cap demo on the episode clock.
//   const L=require('./lib.js'); const sc=L.scene(3,{x:{ins:120,vil:400}}); const C=sc.C; ... ; module.exports=L.out(sc,{LOC:'kitchen'});
// scene(n): window [T0, T0+DUR) from the Shot List; talk() puts a talking mouth on every dialogue line of the window
// (start and length from part1_audio_cues.json and the voice files, so lip movement follows the mix).
// Render: FF_PAGE=<page> node tools/fight_cap.js <outdir> scenes/scNN.js  (frames only; sound comes from the episode mix)
const fs=require('fs'),path=require('path'),cp=require('child_process');
const EP=path.resolve(__dirname,'..'),TOOLS=path.resolve(EP,'../../skills/fine-family-studio/tools');
const {Choreo}=require(path.join(TOOLS,'fight_choreo.js'));
const ID={Fine:'ins',Mina:'min',Pip:'pip',Gramps:'gra','Young Gramps':'ygr',Dot:'dot',Brick:'bri',Krell:'vil',Mayor:'may',Chef:'che',Clerk:'cle',Guard:'gua'};
function windows(){  // scene -> [start, end] from the Shot List main table
  const st={};let last=null;
  for(const l of fs.readFileSync(path.join(EP,'part1_shotlist.md'),'utf8').split('\n')){const c=l.split('|').map(x=>x.trim());
    if(c.length>12&&/^\d+:\d\d$/.test(c[3])){const [m,s]=c[3].split(':').map(Number),t=m*60+s;if(!(c[1] in st))st[c[1]]=[t,null];if(last&&last!==c[1]&&st[last][1]==null)st[last][1]=t;last=c[1];}}
  return st;}
const dur=f=>+cp.execFileSync('ffprobe',['-v','error','-show_entries','format=duration','-of','csv=p=0',f]).toString();
function scene(n,opts){
  const W=windows()[String(n)];if(!W)throw new Error('no scene '+n);   // opts.win=[a,b]: only seconds a..b of the scene (a cutaway clip)
  const T0=W[0]+(opts.win?opts.win[0]:0),T1=opts.win?W[0]+opts.win[1]:W[1],DUR=+(T1-T0).toFixed(2);if(T1>W[1]||T0>=T1)throw new Error('bad win');
  const C=Choreo(opts);
  const lines=JSON.parse(fs.readFileSync(path.join(EP,'part1_audio_cues.json'))).cues.filter(c=>c.layer==='DLG'&&c.t>=T0&&c.t<T1&&!c.mute)
    .map(c=>{const who=c.desc.split(':')[0];return {t:+(c.t-T0).toFixed(2),who,id:ID[who],snd:c.snd,text:c.desc.slice(who.length+2),d:+dur(path.join(EP,c.snd)).toFixed(2)};});
  // hit-stops freeze frames, so timeline time t plays at output time t+F(t)/30; at(o) gives the timeline time that plays at output o
  const F=t=>C.EV.reduce((a,e)=>a+(e[0]<t?FZ(e):0),0),X=t=>{const w=sc.slow;return w?Math.min(Math.max(t-w[0],0),w[1]-w[0])*(1/w[2]-1):0;},
    outT=t=>t+F(t)/30+X(t),at=o=>{let lo=0,hi=o;for(let i=0;i<50;i++){const m=(lo+hi)/2;if(outT(m)<o)lo=m;else hi=m;}return +lo.toFixed(3);};   // sc.slow=[t0,t1,rate] (slow motion) also counts; bisection: output time only grows
  // mouth shapes from the real voice take (Rhubarb Lip Sync, ../lipsync/line_NN.json: A-H, X); times go through at() like every event
  C.GEST=[];const lips=[];const talk=(skip=[])=>{lines.forEach(q=>{if(!q.id||skip.includes(q.who))return;C.EV.push([at(q.t+.08),'talk',1,q.id,0,+Math.max(.3,q.d-.15).toFixed(2)]);
    const lp=path.join(EP,'lipsync',path.basename(q.snd).replace(/\.\w+$/,'.json'));
    if(fs.existsSync(lp)){const mc=JSON.parse(fs.readFileSync(lp)).mouthCues;lips.push({who:q.id,cues:mc.map(m=>[at(q.t+m.start),m.value]).concat([[at(q.t+q.d),'X']])});
     // R17 talk gestures: on the stressed syllables (longest open-vowel mouth shapes D/C/E), one per ~4 s of speech; the kind follows the words
     const kind=/\?\s*$/.test(q.text)?'ask':/\b(you|your|look|there|that one|him|her)\b/i.test(q.text)?'point':/!/.test(q.text)?'beat':'open',n=q.d<1.2?0:q.d<4?1:q.d<8?2:3,pk=[];
     mc.filter(m=>'DCE'.includes(m.value)&&m.start>.3&&m.end<q.d-.3).sort((x,y)=>(y.end-y.start)-(x.end-x.start)).forEach(m=>{if(pk.length<n&&pk.every(p=>Math.abs(p-m.start)>1.5))pk.push(m.start);});
     pk.forEach((p,i)=>C.GEST.push([at(q.t+p-.25),q.id,i?'open':kind]));}
    else console.error('lipsync: missing',lp);});return lines;};   // call last: after every hit is placed
  // fight on the beat: scene-local output times of the fight score's beats (any MUS cue with a <name>.beats.json next to it)
  const beats=[];JSON.parse(fs.readFileSync(path.join(EP,'part1_audio_cues.json'))).cues.filter(c=>c.layer==='MUS').forEach(c=>{const bf=path.join(TOOLS,'..','assets',c.snd).replace(/\.\w+$/,'.beats.json');if(!fs.existsSync(bf))return;
    const off=c.off||0;JSON.parse(fs.readFileSync(bf)).forEach(b=>{const t=+(c.t+b-off-T0).toFixed(3);if(b>=off&&b-off<(c.d||1e9)&&t>=0&&t<DUR)beats.push(t);});});beats.sort((a,b)=>a-b);
  // on(o,m,spd): timeline start of strike m so its contact plays on the beat nearest output time o (call in time order: earlier hit-stops count)
  const on=(o,m,spd=1)=>{const b=beats.length?beats.reduce((p,q)=>Math.abs(q-o)<Math.abs(p-o)?q:p):o;return +(at(b)-lead(m,spd)).toFixed(3);};
  const sc={n,C,T0,DUR,lines,lips,talk,at,F,X,beats,on,slow:null,start:{ins:opts.x.ins,vil:opts.x.vil}};return sc;}
function out(sc,extra={}){
  const C=sc.C;Object.keys(C.S).forEach(id=>{if(!C.S[id].some(r=>r[0]<=0))C.S[id].push([0,'idle',sc.start[id]??C.X[id],id==='vil'?-1:1]);});   // no row at t=0 -> the character drifts
  Object.keys(C.S).forEach(id=>C.S[id].sort((a,b)=>a[0]-b[0]));C.EV.sort((a,b)=>a[0]-b[0]);
  const MOODS=['angry','confused','embarrassed','excited','happy','love','neutral','sad','scared','sick','sleepy','surprised'];   // the page's moods; anything else silently falls back
  for(const id in C.MOOD)C.MOOD[id].forEach(r=>{if(!MOODS.includes(r[1]))throw new Error(`scene ${sc.n}: unknown mood ${r[1]} for ${id} at ${r[0]}`);});
  const TL=sc.DUR-sc.F(1e9)/30-sc.X(1e9);   // the timeline is shorter than the scene by the frozen frames
  const late=[].concat(...Object.values(C.S).map(L=>L.filter(r=>r[0]>TL)),C.EV.filter(e=>e[0]>TL));if(late.length)throw new Error(`scene ${sc.n}: rows after the timeline end (${TL.toFixed(2)} s): `+JSON.stringify(late.slice(0,3)));
  const o={NOUMB:1,TITLE:'',SUB:'',WINNER:'',NOFADE:1,VILSPEC:'krl',WATCH:1,SLOW:null,CAM:[[0,'wide']],MUSIC:[],AMBI:null,FRAMES:Math.round(sc.DUR*30)};
  for(const k of Object.keys(C)){const v=C[k];if(/^[A-Z]+$/.test(k)&&typeof v!=='function'&&!['X','DIR'].includes(k)&&v!=null&&!(Array.isArray(v)&&!v.length)&&!(typeof v==='object'&&!Array.isArray(v)&&!Object.keys(v).length))o[k]=v;}   // only what the scene uses: empty defaults upset fight_cap
  if(sc.slow)o.SLOW=sc.slow;if(sc.lips.length)o.LIPS=sc.lips;
  return Object.assign(o,{EV:C.EV,S:C.S,MOOD:C.MOOD,start:sc.start,T0:sc.T0},extra);}   // EV, S, MOOD are always read
const FREEZE={1:0,2:2,3:4},FZ=e=>e[1]==='hit'?FREEZE[e[2]]:e[1]==='block'?1:e[1]==='clash'?2:e[1]==='fall'&&e[5]==='slam'?2:e[1]==='beamclash'?2:0;   // as fight_cap.js
const lead=(m,spd=1)=>{const c=Choreo({x:{ins:0,vil:50}});return ['laser','blast'].includes(m)?c[m](0,'ins'):c.strike(0,'ins',m,{spd});};   // laser/blast: time to the shot landing   // seconds from a strike's start to its contact
// the street after Krell's attack in scene 5: the holes he blasted (x, y above the street, radius) and the crater in the cobbles stay in every later scene
const ruin=(lv=2,more=[])=>({t:-10,lv,holes:[[192,-94,13],[175,-42,11],[24,-94,13]].concat(more),craters:[[96,1]]});   // more: extra holes for one stretch of town
module.exports={scene,out,ID,lead,ruin};
