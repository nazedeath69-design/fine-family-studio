// continuity.js [NN ...]: scene-to-scene continuity check (screen direction / entrance-exit rule).
// Runs every scene headless (no frames drawn, ~10 s each), reads each character's screen x, facing and visibility on the
// scene's first and last frame (fight_cap.js "ends"), and compares each cut. Flags, for a character seen on both sides of a cut:
//   SIDE  - same place, the character moved in the world (> 30 px) AND on screen (> 60 px of 240) across the cut: reads as a teleport
//   ORDER - same place, two characters swap left/right across the cut
//   FACE  - same place, facing flips across the cut
//   EXIT  - walked out of frame on one side in scene A, but stands on that same side at the start of B (should enter from the other side)
// Not flagged: off-frame only because of a camera push (no walk toward that side); ORDER for anyone who starts B off-frame (an entrance).
// Same place = same LOC and street set. Results cached in /tmp/vid/ct; pass scene numbers to refresh just those.
const fs=require('fs'),path=require('path'),cp=require('child_process');
const ORDER='01 02 03 04 05 06 07 08a 08m 08b 09 10 11 12 13 14 15 16 17 18 19 20 21'.split(' ');
const TOOLS=path.resolve(__dirname,'../../../skills/fine-family-studio/tools'),PAGE=path.resolve(TOOLS,'../assets/fine_family_pixel.html');
const fresh=new Set(process.argv.slice(2));
const place=n=>{const s=fs.readFileSync(path.join(__dirname,`sc${n}.js`),'utf8');return (s.match(/LOC:'(\w+)'/)||[])[1]+'/'+((s.match(/STREET:'(\w+)'/)||[])[1]||'');};
const ends=n=>{const d=`/tmp/vid/ct/${n}`,f=path.join(d,'fight_events.json');
  if(fresh.has(n)||!fs.existsSync(f)||fs.statSync(f).mtimeMs<fs.statSync(path.join(__dirname,`sc${n}.js`)).mtimeMs){fs.mkdirSync(d,{recursive:true});
    cp.execFileSync('node',[path.join(TOOLS,'fight_cap.js'),'.',path.join(__dirname,`sc${n}.js`)],{cwd:d,env:{...process.env,FF_ONLY:'999999',FF_PAGE:PAGE},stdio:'ignore'});}
  return JSON.parse(fs.readFileSync(f)).ends;};
let flags=0;const E={};ORDER.forEach(n=>E[n]=ends(n));
for(let i=1;i<ORDER.length;i++){const a=ORDER[i-1],b=ORDER[i],A=E[a].last,B=E[b].first,same=place(a)===place(b);
  for(const id in B){const q=A[id],r=B[id];if(!q||r[2])continue;const on=x=>x>-10&&x<250;
    if(!q[2]&&on(q[0])&&on(r[0])){if(same&&Math.abs(q[0]-r[0])>60&&!(q[3]!=null&&Math.abs(q[3]-r[3])<=30)){flags++;console.log(`SIDE sc${a}->sc${b} ${id}: x ${q[0]} -> ${r[0]}`);}
      if(same&&q[1]!==r[1]){flags++;console.log(`FACE sc${a}->sc${b} ${id}: dir ${q[1]} -> ${r[1]}`);}}
    else if(!q[2]&&on(r[0])&&E[a].first[id]&&Math.sign(q[3]-E[a].first[id][3])===Math.sign(q[0]-120)&&!on(q[0])&&q[0]>-200&&q[0]<440&&Math.abs(q[0]-120)>60&&Math.sign(q[0]-120)===Math.sign(r[0]-120)&&Math.abs(r[0]-120)>60){flags++;console.log(`EXIT sc${a}->sc${b} ${id}: left at x ${q[0]}, starts at x ${r[0]} (same side)`);}}
  if(place(a)===place(b)){const ids=Object.keys(B).filter(id=>A[id]&&!A[id][2]&&!B[id][2]&&A[id][3]!=null&&B[id][0]>-10&&B[id][0]<250);   // world x: zoom-proof
    for(let i2=0;i2<ids.length;i2++)for(let j=i2+1;j<ids.length;j++){const u=ids[i2],v=ids[j],da=A[u][3]-A[v][3],db=B[u][3]-B[v][3];if(Math.abs(da)>8&&Math.abs(db)>8&&Math.sign(da)!==Math.sign(db)){flags++;console.log(`ORDER sc${a}->sc${b} ${u}/${v}: ${da>0?u+' right of '+v:u+' left of '+v} -> swapped`);}}}}
console.log(`continuity: ${flags} flag(s) over ${ORDER.length-1} cuts`);
