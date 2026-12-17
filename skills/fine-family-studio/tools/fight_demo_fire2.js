// ~11 s demo: a blast lights the crate behind Tock, fire spreads crate -> parcel -> crate, Tock burns and hops out,
// Fine fetches the extinguisher and douses Tock and the row of props; scorch marks stay on the pavement.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:70,vil:140}});
C.mood('ins',0,'angry').mood('vil',0,'angry');
C.guard('ins',0).guard('vil',0);
const tb=C.blast(.3,'ins');                               // launches Tock into the crate; the crate catches
C.mood('vil',tb,'surprised');C.mood('ins',tb+.8,'scared');
C.move('vil',tb+1.0,'getup');
const th=C.burn('vil',tb+2.3);                            // hops out on fire
C.mood('vil',th,'scared');C.guard('vil',th);
C.go('ins',tb+1.6,96);                                    // Fine steps in
const te=C.extinguish(th+.2,'ins');                       // douses Tock and the props behind him
C.mood('vil',te,'sad');C.mood('ins',te,'happy');C.guard('ins',te);C.guard('vil',te);
['ins','vil'].forEach(id=>C.S[id].sort((a,b)=>a[0]-b[0]));C.EV.sort((a,b)=>a[0]-b[0]);
module.exports={TITLE:'FIRE II',SUB:null,WINNER:'INSPECTOR FINE',start:{ins:70,vil:140},S:C.S,MOOD:C.MOOD,EV:C.EV,SLOW:null,
 CAM:[[0,'wide']],PROPS:[{k:'crate',x:158,y:-1},{k:'parcel',x:176,y:4},{k:'crate',x:194,y:-1}],FRAMES:Math.round((te+3.5)*30)};
