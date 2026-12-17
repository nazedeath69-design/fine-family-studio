// ~15 s demo: Tock's breath sets a crate and parcel alight, two firefighters run in, couple a hose to the hydrant and
// blast the fire out (soaking Tock); then rain starts, so Tock's next breath can't light anything and Fine's flames go out.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:48,vil:140}});
C.add('fir',268,-1).add('fi2',280,-1);
C.mood('ins',0,'angry').mood('vil',0,'angry');
C.guard('ins',0).guard('vil',0);
C.breath(.3,'vil',{res:'shield'});                        // the crate and parcel between them catch
C.mood('ins',2.0,'scared');
C.go('fir',1.6,210,1).go('fi2',1.8,222,1);                 // firefighters run in from the right
C.guard('fir',3.4).guard('fi2',3.4);C.mood('vil',3.2,'surprised');
const tu=C.hoseUp('fir',3.5);                              // couples the hose to the hydrant
const th=C.hose('fir',tu,3.2,{hit:['vil']});               // long stream: fire out, Tock soaked and sputtering
C.mood('vil',th,'angry');C.mood('ins',th,'happy');C.guard('fir',th);C.guard('vil',th);
C.rain(th+.4,th+8);                                        // rain sets in
C.mood('fir',th+.6,'happy');C.mood('fi2',th+.6,'happy');
const tb=C.breath(th+1.4,'vil');                           // Fine catches fire, the rain puts it out; nothing else will light
C.mood('ins',tb+.2,'scared');C.mood('ins',tb+1.6,'happy');C.mood('vil',tb+1.4,'sad');
Object.keys(C.S).forEach(id=>C.S[id].sort((a,b)=>a[0]-b[0]));C.EV.sort((a,b)=>a[0]-b[0]);
module.exports={TITLE:'FIREFIGHTERS',SUB:null,WINNER:'INSPECTOR FINE',start:{ins:48,vil:140},S:C.S,MOOD:C.MOOD,EV:C.EV,SLOW:null,EXTRA:C.EXTRA,RAIN:C.RAIN,
 CAM:[[0,'wide']],PROPS:[{k:'crate',x:98,y:-1},{k:'parcel',x:114,y:4},{k:'hydrant',x:194,y:-2}],FRAMES:Math.round((tb+3.2)*30)};
