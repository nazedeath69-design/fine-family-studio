// ~14 s demo (alarm, footprints and heat shimmer show here too): Tock's fire breath lights a crate and parcel (smoke drifts right), Fine douses them and Tock - the water pools,
// Tock charges through the puddle and slips onto his back; his next breath sets Fine alight and the sprinkler above puts him out.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:60,vil:150}});
C.mood('ins',0,'angry').mood('vil',0,'angry');
C.guard('ins',0).guard('vil',0);
C.breath(.3,'vil',{res:'shield'});                        // Fine's shield; the crate and parcel between them catch
C.mood('ins',2.0,'scared');
const te=C.extinguish(2.6,'ins');                        // douses the props and Tock; puddle ~115-175
C.mood('vil',te-.6,'angry');C.guard('ins',te);
C.go('vil',te+.2,142,1);                                 // charges...
const ts=C.slip('vil',te+.5);                            // ...and slips in the puddle
C.mood('vil',ts-.9,'surprised');C.mood('ins',ts-.6,'happy');
C.move('vil',ts+.2,'getup');C.mood('vil',ts+.8,'angry');const tg=ts+.2+1.3;C.guard('vil',tg);
C.go('vil',tg+.1,100);C.mood('ins',tg,'angry');
const tb=C.breath(tg+.6,'vil');                           // Fine catches fire
C.mood('ins',tb+.3,'scared');
C.sprinkler(tb+1.0,64,5);                                 // the sprinkler above Fine puts him out
C.mood('ins',tb+2.4,'happy');C.mood('vil',tb+2.4,'sad');C.guard('ins',tb+1.2);
['ins','vil'].forEach(id=>C.S[id].sort((a,b)=>a[0]-b[0]));C.EV.sort((a,b)=>a[0]-b[0]);
module.exports={TITLE:'FIRE III',SUB:null,WINNER:'INSPECTOR FINE',start:{ins:60,vil:150},S:C.S,MOOD:C.MOOD,EV:C.EV,SLOW:null,SPRINK:C.SPRINK,
 CAM:[[0,'wide']],PROPS:[{k:'crate',x:100,y:-1},{k:'parcel',x:120,y:4}],FRAMES:Math.round((tb+4.6)*30)};
