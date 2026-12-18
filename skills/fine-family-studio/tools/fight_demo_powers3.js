// ~13 s demo: a laser deflected off a shield lights a parcel, a blast lights the crate Tock falls into,
// Tock hops out on fire, then lifts the burning crate with his mind and hurls it: Fine catches fire.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:70,vil:140}});
C.mood('ins',0,'angry').mood('vil',0,'angry');
C.guard('ins',0).guard('vil',0);
C.laser(.3,'vil',{res:'shield'});                         // Fine's shield stops the laser; the sparks light the parcel
const tb=C.blast(2.4,'ins');                              // blast launches Tock into the crate, which bursts into flame
C.mood('vil',tb,'surprised');
C.move('vil',tb+1.0,'getup');C.mood('vil',tb+1.4,'scared');
const th=C.burn('vil',tb+1.0+1.3);                        // hops out of the fire patting the flames
C.mood('vil',th,'angry');C.guard('vil',th);
const tc=C.telekinesis(th+.3,'vil');                      // lifts the burning crate from behind him and hurls it
C.mood('ins',tc,'scared');
const tf=C.burn('ins',tc+.9);                             // Fine is set alight and hops it out
C.mood('ins',tf+.3,'angry');C.guard('ins',tf);
['ins','vil'].forEach(id=>C.S[id].sort((a,b)=>a[0]-b[0]));C.EV.sort((a,b)=>a[0]-b[0]);
module.exports={TITLE:'FIRE',SUB:null,WINNER:'WARDEN TOCK',start:{ins:70,vil:140},S:C.S,MOOD:C.MOOD,EV:C.EV,SLOW:null,
 CAM:[[0,'wide']],PROPS:[{k:'parcel',x:92,y:4},{k:'crate',x:158,y:-1}],MUSIC:[[0,'fight_drums',0]],AMBI:['amb_street',-6],FRAMES:Math.round((tf+2.4)*30)};
