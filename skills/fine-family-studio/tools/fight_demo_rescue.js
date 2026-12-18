// ~15 s demo: Tock's breath lights a crate, a fire truck pulls in (siren, flashing lights), Fine's blast knocks Tock onto the
// hydrant - the cap bursts and a geyser soaks him; one firefighter puts the crate out, the other carries Tock away over his shoulder.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:50,vil:120}});
const ta=C.truck(1.0,300,205,{d:2.5,dir:-1,lights:14});    // arrives at 3.5
C.add('fir',178,-1,'neutral',{show:ta+.2}).add('fi2',196,-1,'neutral',{show:ta+.5});
C.EV.push([+(ta+.1).toFixed(3),'door',1,'fir',0],[+(ta+.4).toFixed(3),'door',1,'fi2',0]);   // cab doors as the crew climbs out
C.mood('ins',0,'angry').mood('vil',0,'angry');
C.guard('ins',0).guard('vil',0);
C.breath(.3,'vil',{res:'shield'});                         // the crate between them catches
C.mood('ins',2.0,'scared').mood('vil',2.6,'surprised');
const tb=C.blast(2.9,'ins');                               // launches Tock onto the hydrant
C.burst(+(tb+.62).toFixed(3),168,4);                       // the cap pops, a geyser soaks him
C.mood('vil',tb,'sad');C.mood('ins',tb+.8,'happy');
C.go('fi2',ta+1.0,122);const te=C.extinguish(ta+2.4,'fi2',{res:'none'});C.guard('fi2',te);   // second firefighter douses the crate
const cx=C.carrySpot('vil');C.go('fir',tb+3.6,cx);                                          // first one walks over to Tock...
const tc=C.carry('fir','vil',tb+4.9,{dirW:1});                                               // ...and carries him off to the right
C.mood('fir',tb+4.9,'happy');C.move('ins',tb+5.4,'victory');C.mood('ins',tb+5.4,'happy');
Object.keys(C.S).forEach(id=>C.S[id].sort((a,b)=>a[0]-b[0]));C.EV.sort((a,b)=>a[0]-b[0]);
module.exports={TITLE:'RESCUE',SUB:null,WINNER:'INSPECTOR FINE',start:{ins:50,vil:120},S:C.S,MOOD:C.MOOD,EV:C.EV,SLOW:null,EXTRA:C.EXTRA,TRUCK:C.TRUCK,GEYSER:C.GEYSER,
 CAM:[[0,'wide']],PROPS:[{k:'crate',x:85,y:-1},{k:'hydrant',x:168,y:-2}],FRAMES:Math.round((tc+1.2)*30)};
