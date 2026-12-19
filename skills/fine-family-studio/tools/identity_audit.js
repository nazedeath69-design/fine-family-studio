// identity_audit.js [--lock]: identity lock bible + drift and clone audit (Master Fix Directory sections 2 and 3).
//   --lock   write library/identity_lock.json from the page's SPECS for the locked cast (palette, head, hat, accessories).
//   default  compare the page's SPECS with the lock: any change to a locked character is drift (exit 1);
//            then scan every scene: two NPCs with the same look standing within 40 px at the start are an adjacent clone (exit 1).
const fs=require('fs'),path=require('path'),vm=require('vm');
const R=path.resolve(__dirname,'..'),PAGE=path.join(R,'assets/fine_family_pixel.html'),LOCK=path.join(R,'library/identity_lock.json');
const SC=path.resolve(R,'../../episodes/one_turn/scenes');
const CAST=['ins','min','pip','gra','dot','bri','krl','kp1','kp2','kp3','kp4'];
const KEYS=['n','s','hs','es','skin','hair','hc','eye','brow','lip','outfit','shirt','pants','shoe','hat','hatc','scarf','cuff','x','robot'];
function specs(){const h=fs.readFileSync(PAGE,'utf8'),a=h.indexOf('var SPECS={'),b=h.indexOf('\n};',a);const ctx={};vm.runInNewContext(h.slice(a,b+3)+';this.SPECS=SPECS;',ctx);
  // Krell (krl: the episode's villain, VILSPEC), Keepers and the friends are added after the table: run those assignments too
  const extra=[...h.matchAll(/^(?:\["kp1"[^\n]*SPECS\[id\]=[^\n]*|SPECS\.\w+=[^\n]*)$/gm)].map(m=>m[0]);extra.forEach(l=>{try{vm.runInNewContext(l,ctx);}catch(e){}});return ctx.SPECS;}
const pick=s=>{const o={};KEYS.forEach(k=>{if(s&&s[k]!=null)o[k]=s[k];});return o;};
const S=specs();
if(process.argv.includes('--lock')){const L={};CAST.forEach(id=>{if(S[id])L[id]=pick(S[id]);});fs.writeFileSync(LOCK,JSON.stringify(L,null,1));console.log('identity lock: '+Object.keys(L).length+' characters -> '+path.relative(process.cwd(),LOCK));process.exit(0);}
let bad=0;const L=JSON.parse(fs.readFileSync(LOCK,'utf8'));
for(const id in L){const now=pick(S[id]);for(const k of new Set([...Object.keys(L[id]),...Object.keys(now)]))if(JSON.stringify(L[id][k])!==JSON.stringify(now[k])){bad++;console.log(`DRIFT ${id}.${k}: ${JSON.stringify(L[id][k])} -> ${JSON.stringify(now[k])}`);}}
const look=id=>JSON.stringify(pick(S[id]||{}));
fs.readdirSync(SC).filter(f=>/^sc\w+\.js$/.test(f)).forEach(f=>{const src=fs.readFileSync(path.join(SC,f),'utf8'),A=[...src.matchAll(/C\.add\('(\w+)',(-?[\d.]+)/g)].map(m=>[m[1],+m[2]]).filter(a=>!CAST.includes(a[0])&&S[a[0]]);
  for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++)if(look(A[i][0])===look(A[j][0])&&Math.abs(A[i][1]-A[j][1])<40){bad++;console.log(`CLONE ${f}: ${A[i][0]} and ${A[j][0]} look the same, ${Math.abs(A[i][1]-A[j][1])} px apart`);}});
console.log(`identity audit: ${bad} issue(s), ${Object.keys(L).length} locked characters`);process.exit(bad?1:0);
