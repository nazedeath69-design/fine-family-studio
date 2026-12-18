// ~16.5 s look test for One Turn: Krell's visor scan + HUD on Fine, the gauntlet core swap (2 s white glow, fire -> frost) and a frost shot,
// the tower bell (sound ring, HUD static), Mina's camera flash blinding him, then the visor projection of his dying world.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:78,vil:165}});
C.add('min',26,1,'scared');
C.mood('ins',0,'angry').mood('vil',0,'neutral');C.guard('ins',0);
C.scan('vil','ins',.6,{dur:3.2});                            // 10.1: the teal HUD scan over Fine
C.cores([[0,0xff5a2a],[5.0,0x9fe6ff]]);                      // swap: white glow 4-6 s, then frost
C.mood('vil',3.8,'angry');C.guard('vil',3.8);
C.blast(6.3,'vil',{launch:false});C.guard('ins',8.0);         // frost shot
C.scan('vil','ins',7.9,{dur:3.6,jam:[8.5,10.4]});              // second scan, jammed by the bell
C.bell(8.5,236,18);                                           // BONG: the ring crosses the square
const tf=C.flash('min',9.5);                                  // Mina's flash hits the visor
C.mood('vil',tf,'surprised');C.move('vil',tf+.05,'hurt');C.guard('vil',tf+1.2);
C.proj('vil',12.2,16.0);C.mood('vil',12.0,'sad');C.mood('ins',12.4,'sad');   // 19.1: his world, cracking
['ins','vil','min'].forEach(id=>C.S[id].sort((a,b)=>a[0]-b[0]));C.EV.sort((a,b)=>a[0]-b[0]);
module.exports={TITLE:'ONE TURN',SUB:'visor look test',WINNER:'',VILSPEC:'krl',WATCH:1,start:{ins:78,vil:165},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,
 VSCAN:C.VSCAN,VPROJ:C.VPROJ,KCORES:C.KCORES,BELLRING:C.BELLRING,FLASHES:C.FLASHES,SLOW:null,CAM:[[0,'wide']],MUSIC:[[0,'suspense',-4]],AMBI:['amb_street',-14],FRAMES:495};
