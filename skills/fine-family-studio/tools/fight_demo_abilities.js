// ~15 s demo of the abilities: power up, laser vs shield, teleport behind, energy blast, flight, superhero landing, ground pound.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:40,vil:140}});
C.mood('ins',0,'angry').mood('vil',0,'angry');
C.guard('ins',0).guard('vil',0);
C.fly('vil',.3,'powerup');                              // Tock powers up...
C.laser(2.0,'vil',{res:'shield'});                       // ...fires his eye lasers; Fine's shield takes it
C.go('ins',3.55,95,1);                                  // Fine rushes in...
C.fly('ins',4.3,'blinkbehind');                          // ...and blinks behind him
C.mood('vil',4.75,'surprised').turn('vil',4.85);
C.blast(5.05,'ins',{g:3});C.guard('ins',6.5);                             // point-blank energy blast
C.mood('vil',6.2,'angry');C.move('vil',7.3,'getup');C.guard('vil',8.6);
C.fly('vil',8.8,'takeoff');C.move('vil',9.8,'hover');C.fly('vil',10.8,'land');   // Tock flies up and drops in
C.guard('vil',11.8);
const tp=C.groundPound(12.0,'vil');                      // ground pound shockwave launches Fine
C.mood('ins',tp,'surprised');C.move('ins',tp+1.4,'getup');C.guard('ins',tp+2.7);
['ins','vil'].forEach(id=>C.S[id].sort((a,b)=>a[0]-b[0]));C.EV.sort((a,b)=>a[0]-b[0]);
module.exports={TITLE:'ABILITIES',SUB:null,WINNER:'WARDEN TOCK',start:{ins:40,vil:140},S:C.S,MOOD:C.MOOD,EV:C.EV,SLOW:null,CAM:[[0,'wide']],MUSIC:[[0,'suspense',-4],[2.0,'fight_drums',0]],AMBI:['amb_street',-6],FRAMES:Math.round((tp+4.5)*30)};
