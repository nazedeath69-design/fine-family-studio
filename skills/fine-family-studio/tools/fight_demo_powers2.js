// ~17 s demo: ice breath freezes props, fire breath sets them alight, telekinetic lift and slam, slow-motion beam struggle.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:75,vil:151}});
C.mood('ins',0,'angry').mood('vil',0,'angry');
C.guard('ins',0).guard('vil',0);
C.breath(.4,'ins',{ice:true});                           // Fine's ice breath freezes the crate and parcel and chills Tock
C.go('vil',2.3,151);
C.breath(2.8,'vil');                                      // Tock's fire breath melts them and sets them alight
C.mood('ins',3.4,'scared').mood('ins',4.6,'angry');C.go('ins',4.4,75);
const tl=C.tkLift(5.0,'vil');                             // Tock lifts Fine with his mind and slams him down
C.mood('ins',5.3,'scared').mood('ins',tl,'angry');C.go('ins',tl,75);
const tw=C.beamClash(tl+.3,'ins',{slow:true});            // beam struggle, slow motion as Fine pushes through
C.mood('vil',tw,'surprised');C.move('vil',tw+1.4,'getup');C.guard('vil',tw+2.7);C.guard('ins',tw+.6);
['ins','vil'].forEach(id=>C.S[id].sort((a,b)=>a[0]-b[0]));C.EV.sort((a,b)=>a[0]-b[0]);
const SLOWX=(C.SLOW[1]-C.SLOW[0])*(1/C.SLOW[2]-1);
module.exports={TITLE:'POWERS II',SUB:null,WINNER:'INSPECTOR FINE',start:{ins:75,vil:151},S:C.S,MOOD:C.MOOD,EV:C.EV,SLOW:C.SLOW,
 CAM:[[0,'wide'],[tl+.3+.2*3.6,'two',{z:1.5,ease:true}],[tw+.3,'wide',{ease:true}]],PROPS:[{k:'crate',x:111,y:-1},{k:'parcel',x:121,y:4}],MUSIC:[[0,'suspense',-3],[6.5,'fight_drums',0]],AMBI:['amb_street',-6],FRAMES:Math.round((tw+3.6+SLOWX)*30)};
