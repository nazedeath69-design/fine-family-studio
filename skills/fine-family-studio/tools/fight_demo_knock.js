// prop test: Brick slips on the wet pavement and falls back into a trash can (auto knock-over), then Fine's
// running stop bumps a plant pot that smashes (forced with C.knock). Checks tipping, litter, shards and sound.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:40,vil:300}});
C.hide('vil',0);C.idle('ins',0);C.prop('trashcan',188);C.prop('plant',96);
C.add('bri',150,-1,'neutral');C.move('bri',1.5,'fall');
C.go('ins',3.4,82,1);C.knock(4.4,96,1);C.look(5.2,96);
module.exports={TITLE:'OOPS',SUB:null,WINNER:'',SLOW:null,start:{ins:40,vil:300},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,HIDE:C.HIDE,
 CAM:[[0,'wide',{x:130}]],PROPS:C.PROPS,FRAMES:8*30};
