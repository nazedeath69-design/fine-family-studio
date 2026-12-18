// ~9 s look test: Sovereign Krell (in the vil slot) drops in, powers his gauntlet and fires; Fine's shield takes it.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:60,vil:150}});
C.mood('ins',0,'surprised').mood('vil',0,'angry');
C.guard('ins',0);C.move('vil',0,'hover');
C.fly('vil',.8,'land');                                  // the Sovereign touches down
C.mood('ins',2.0,'angry');C.guard('vil',2.0);
C.fly('vil',2.6,'powerup');                              // gauntlet core flares
C.blast(4.3,'vil',{res:'shield',launch:false});      // gauntlet blast, Fine's shield takes it
C.guard('vil',5.9);C.guard('ins',5.9);
['ins','vil'].forEach(id=>C.S[id].sort((a,b)=>a[0]-b[0]));C.EV.sort((a,b)=>a[0]-b[0]);
module.exports={TITLE:'SOVEREIGN KRELL',SUB:'look test',WINNER:'',VILSPEC:'krl',start:{ins:60,vil:150},S:C.S,MOOD:C.MOOD,EV:C.EV,SLOW:null,CAM:[[0,'wide']],MUSIC:[[0,'suspense',-4]],AMBI:['amb_street',-6],FRAMES:270};
