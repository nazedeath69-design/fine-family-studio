// cutplan.js: finds dead time (nobody moving, talking or casting) in every scene and writes ../cuts.json - the spans the edit removes.
// Run: node cutplan.js [--v]. Keeps KEEP s of each idle span (half after the last action, half before the next), more on the emotional holds;
// a cut lands on a camera change when one falls inside the span; inside a fight score it removes whole beats so the hits stay on the music.
const fs=require('fs'),path=require('path');
const ORDER="01 02 03 04 05 06 07 08a 08m 08b 09 10 11 12 13 14 15 16 17 18 19 20 21".split(' ');
const MTAIL={'03':.5,'04':.5};   // R17 match cuts: the walk-out ends the scene, the next opens in stride
const MIN=2.0,KEEP=1.0,TAIL=1.0,BEAT=60/143.55;
const HOLD={'08b':2.2,'11':2.0,'15':2.0,'16':2.2,'19':2.0};   // emotional beats breathe longer
const SKIP=['21','08m'];                                     // the sky-filling finale and the 5 s memory stay whole
const FIGHTS=[[344,364],[414,524],[764,812],[904,954],[970,994]];
const CUES=JSON.parse(fs.readFileSync(path.join(__dirname,'..','part1_audio_cues.json'))).cues.filter(c=>['SFX','MEME','ANIME'].includes(c.layer)&&c.why!=='Every blow is heard'&&!c.d);
const cuts=[],V=process.argv.includes('--v');
for(const n of ORDER){if(SKIP.includes(n))continue;const m=require(path.join(__dirname,'sc'+n+'.js')),D=m.FRAMES/30,A=[],P=(a,b,w)=>A.push([a,Math.max(a,b),w]);
 for(const id in m.S){const L=m.S[id];let x=L[0][2];L.forEach((r,i)=>{const nx=L[i+1]?L[i+1][0]:1e9;
  if(r[1]==='go'){const v=r[4]?80:id.startsWith('kp')?30:id==='gra'?26:40,d=Math.min(Math.abs(r[2]-x)/v+.3,nx-r[0]);if(Math.abs(r[2]-x)>2)P(r[0],r[0]+d,id+' go');x=r[2];}
  else if(r[1]==='m'){P(r[0],r[0]+Math.min(nx-r[0],(+r[5]>0?1.2/ +r[5]:1)),id+' '+r[2]);if(typeof r[3]==='number')x=r[3];}
  else if(r[1]!=='idle')P(r[0],r[0]+.6,id+' '+r[1]);});}
 (m.EV||[]).forEach(e=>{if(e[1]==='talk')P(e[0],e[0]+e[5],e[3]+' talk');else P(e[0]-.2,e[0]+.4,e[1]);});
 const W=(k,f)=>(Array.isArray(m[k])?m[k]:m[k]?[m[k]]:[]).forEach(q=>{const r=f(q);if(r)P(r[0],r[1],k);});
 W('VSCAN',q=>[q.t,q.t+q.dur]);W('INSERTS',q=>[q.t0,q.t1]);W('VPROJ',q=>[q.t0,q.t1]);W('STAIRWALK',q=>[q.t0,q.t1]);W('OVERLOOK',q=>[q.t0,q.t1]);
 W('STARS',q=>[q.t0,q.t0+q.dur]);W('KBEAM',q=>[q.t0,q.t1]);W('COLLAPSE',q=>[q.t,q.t+2.6]);W('SMASH',q=>[q.t,q.t+1.5]);W('FLY',q=>[q.t0,q.t1+.8]);
 W('KBLAST',q=>[q.t0,q.t1+.6]);W('CRASH',q=>[q.t,q.t+1]);W('SKYCRACK',q=>q.t0>0?[q.t0,q.t0+4]:null);(m.VIEWFINDER||[]).forEach(v=>P(v[0],v[1],'viewfinder'));
 if(m.GATE)(m.GATE.hits||[]).forEach(h=>P(h,h+.6,'gate'));if(m.GSHATTER&&m.GSHATTER.t>0)P(m.GSHATTER.t,m.GSHATTER.t+2,'gshatter');
 for(const id in (m.MOOD||{}))m.MOOD[id].forEach(r=>{if(r[0]>.2)P(r[0],r[0]+.8,id+' mood '+r[1]);});   // a face change is acting, not dead time
 CUES.filter(c=>c.t>=m.T0&&c.t<m.T0+D).forEach(c=>P(c.t-m.T0,c.t-m.T0+.8,'cue '+c.desc.slice(0,30)));   // a placed sound marks a story beat
 (m.LIFT||[]).forEach(l=>l.keys.forEach((k,i)=>{if(i)P(l.keys[i-1][0],k[0],'lift');}));
 // the timeline runs shorter than the output by hit-stops and slow motion; map with the scene's own freeze count (approx: activity times are timeline times)
 A.sort((a,b)=>a[0]-b[0]);const cams=(m.CAM||[]).map(c=>c[0]);let end=0;const keep=HOLD[n]||KEEP;
 const spans=[];for(const a of A){if(a[0]-end>=MIN&&a[0]<D)spans.push([end,a[0],a[2]]);end=Math.max(end,a[1]);}
 if(D-end>=MIN)spans.push([end,D,'(end)']);
 for(const [a,b,w] of spans){const tail=w==='(end)',kp=tail?(MTAIL[n]??Math.min(keep,TAIL+(HOLD[n]?1:0))):keep;let len=b-a-kp;if(len<.6)continue;
  let c1=tail?b:b-kp/2,c0=c1-len;const cam=cams.find(c=>c>a+.4&&c<b-.2);if(cam!=null&&!tail){c1=cam;c0=Math.max(a+.4,c1-len);len=c1-c0;}
  const A0=m.T0+c0;if(FIGHTS.some(f=>A0>=f[0]&&A0<f[1])){len=Math.floor(len/BEAT)*BEAT;if(len<BEAT)continue;c0=c1-len;}
  cuts.push({sc:n,t0:+(m.T0+c0).toFixed(3),t1:+(m.T0+c1).toFixed(3),before:w});if(V)console.log(`sc${n} ${c0.toFixed(1)}-${c1.toFixed(1)} (-${len.toFixed(1)} s) before ${w}`);}}
// R15 pause scan: conversation gaps the activity rule keeps (a face change sits in them), closed by hand to about 1.7 s
for(const [sc,t0,t1,w] of [['12',683.6,686.4,'Brick soup -> Dot'],['19',1018.85,1020.2,'Krell -> Fine'],['20',1049.0,1050.3,'Brick sorry -> Pip'],['16',887.2,892.0,'Mina -> Gramps (R16)']])cuts.push({sc,t0,t1,before:'hand cut: '+w});
cuts.forEach(c=>{c.t0=Math.round(c.t0*30)/30;c.t1=Math.round(c.t1*30)/30;});   // whole frames: the picture drops exactly the frames the audio clock drops
cuts.sort((a,b)=>a.t0-b.t0);for(let i=1;i<cuts.length;i++){const g=cuts[i].t0-cuts[i-1].t1;if(g>1e-6&&g<.6){cuts[i].t0-=g;cuts[i].t1-=g;}}   // R17: no picture sliver under 0.6 s between two cuts (a micro jump cut): slide the later cut back to join, same length
for(let i=cuts.length-1;i>0;i--)if(cuts[i].t0<=cuts[i-1].t1+1e-6){cuts[i-1].t1=Math.max(cuts[i-1].t1,cuts[i].t1);cuts.splice(i,1);}   // overlapping or touching cuts become one
fs.writeFileSync(path.join(__dirname,'..','cuts.json'),JSON.stringify(cuts,null,0));
console.log(cuts.length,'cuts,',cuts.reduce((s,c)=>s+c.t1-c.t0,0).toFixed(1),'s removed');
