// 11 s demo of the two-body moves: wall kick, grab and throw, tackle to the floor.
// node fight_cap.js out fight_demo_grapple.js && python3 fight_audio.py (in out)
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:60,vil:160}});
C.mood('ins',0,'angry').mood('vil',0,'angry');
C.guard('ins',0).guard('vil',0);
C.go('vil',.1,96,1).go('ins',.15,50);                 // Tock presses Fine back toward the wall
C.wallKick(1.0,'ins',{g:3,rs:1.2});                     // Fine runs up the wall and flies back with a kick
C.mood('vil',1.8,'surprised').mood('vil',2.6,'angry');
C.go('vil',2.7,115);                                      // Tock closes in again...
const t1=C.grabThrow(3.5,'vil');                         // ...but Tock grabs Fine and slams him over his head
C.mood('ins',4.3,'sad').mood('ins',t1,'angry');
C.go('ins',t1,166);                                      // Fine gets back in range...
const t2=C.tackleFall(t1+.7,'ins');                       // ...and drives Tock to the floor with a tackle
C.mood('vil',t1+1,'surprised').mood('vil',t2,'angry');
C.guard('ins',t2+.2);
['ins','vil'].forEach(id=>C.S[id].sort((a,b)=>a[0]-b[0]));C.EV.sort((a,b)=>a[0]-b[0]);
module.exports={TITLE:'GRAPPLES',SUB:null,WINNER:'INSPECTOR FINE',start:{ins:60,vil:160},S:C.S,MOOD:C.MOOD,EV:C.EV,SLOW:null,CAM:[[0,'wide']],PROPS:[{k:'wall',x:20,y:-2}],FRAMES:Math.round((t2+3.5)*30)};
