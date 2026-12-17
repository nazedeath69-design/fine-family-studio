// ~20 s demo: after the fight Tock is out cold. A firefighter takes the ground ladder off the parked fire truck, raises it
// against the shop front and climbs up to check the upper floor; an ambulance pulls in, two paramedics roll a stretcher
// over, lift Tock onto it, wheel him to the side door and drive off with the siren.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:86,vil:190},dir:{vil:1}});
C.TRUCK={t:-5,x0:62,x1:62,d:.01,dir:1,lights:[0,99]};              // already parked, lights on
C.add('fir',74,-1,'neutral');
C.mood('ins',0,'happy').mood('vil',0,'scared');
C.move('vil',0,'fall');                                            // knocked out
C.fallen('vil',.5);
C.idle('ins',0);
const tg=C.ladder('fir',.6);                                       // pick, carry 48 px left, raise, climb, wave, climb down
const to=C.ambulance(2.0,330,226,{dir:-1});                        // pulls in from the right, door opens at `to`
C.add('med',C.ambDoor()+26,-1,'neutral',{show:to}).add('me2',C.ambDoor()+14,-1,'neutral',{show:+(to+.3).toFixed(2)});
const tl=C.stretcher('med','me2','vil',+(to+.4).toFixed(2));
C.hide('med',+(tl+.6).toFixed(2)).hide('me2',+(tl+.9).toFixed(2));
const te=C.ambLeave(+(tl+1.6).toFixed(2),-110);
C.move('ins',+(tl+1.8).toFixed(2),'victory');
module.exports={TITLE:'AMBULANCE',SUB:null,WINNER:'INSPECTOR FINE',SLOW:null,start:{ins:86,vil:190},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,TRUCK:C.TRUCK,AMB:C.AMB,GURNEY:C.GURNEY,LADDER:C.LADDER,HIDE:C.HIDE,
 CAM:[[0,'wide',{x:120}]],PROPS:[],FRAMES:Math.round((te+.6)*30)};
console.error('ladder down',tg,'load',tl,'end',te);
