// night + rain variant of the arrest demo: headlights, light bars on wet streets, umbrellas, lit windows.
// (the crowd cheers), walks him to the car and puts him in the back; the second officer keeps the crowd back, then the car leaves.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:112,vil:154}});
C.mood('ins',0,'happy').mood('vil',0,'scared');C.lamps(84,196);C.weather(0,{night:1,rain:1});C.grate(60);
C.move('vil',0,'fall');C.fallen('vil',.5);C.idle('ins',0);
const to=C.police(.8,330,205,{dir:-1});                              // door opens at `to`
const door=C.copDoor();
C.add('cop',door-10,-1,'neutral',{show:to}).add('co2',door+8,-1,'neutral',{show:+(to+.3).toFixed(2)});
['stu','tou','che'].forEach((id,i)=>C.add(id,-20,1,'happy',{show:1.2+i*.5}));
C.go('stu',1.2,10).go('tou',1.7,36).go('che',2.2,62);                // the crowd gathers on the left
C.go('co2',+(to+.8).toFixed(2),88);                                  // crowd control
const tu=C.standUp('vil',+(to+.4).toFixed(2));                       // Tock staggers up, facing Fine
C.go('cop',+(to+.6).toFixed(2),C.X.vil+16);
const tc=C.arrest('cop','vil',+(tu+.8).toFixed(2));
C.move('ins',+(tc-.3).toFixed(2),'victory');
C.crowd(['stu','tou','che'],+(tc-.4).toFixed(2),+(tc+3).toFixed(2));
const tl=C.perpWalk('cop','vil',+(tc+.4).toFixed(2));
const tb=C.copsBoard('cop','co2',tl);                                // officers walk to their doors and get in
const tg=+(tb+.5).toFixed(2),te=C.copLeave(tg,-120);
C.crowd(['stu','tou','che'],tg,te+.4);C.move('ins',+(tg+.2).toFixed(2),'victory');
module.exports={TITLE:'NIGHT ARREST',SUB:null,WINNER:'INSPECTOR FINE',SLOW:null,start:{ins:112,vil:154},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,COP:C.COP,HIDE:C.HIDE,WEATHER:C.WEATHER,LAMPS:C.LAMPS,GRATES:C.GRATES,
 CAM:[[0,'wide',{x:120}]],PROPS:[],MUSIC:[[0,'suspense',-5]],FRAMES:Math.round((te+.8)*30)};
console.error('cuffed',tc,'load',tl,'end',te);
