// ~12 s crowd check: three bystanders wait on the pavement (idle life: glances, a chat, a point); an ambulance pulls up
// where two of them stand and they step aside on their own (parting), then return after it leaves.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:60,vil:300}});
C.hide('vil',0);C.idle('ins',0);C.lamps(84,196);
C.add('stu',150,1,'happy').add('tou',176,-1,'happy').add('che',214,-1,'neutral');C.balloons('che',5).balloonEscape('che',2.6,2);
const ta=C.ambulance(4.5,340,190,{dir:-1});C.ambLeave(ta+3.5,-140);
module.exports={TITLE:'CROWD',SUB:null,WINNER:'',SLOW:null,start:{ins:60,vil:300},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,HIDE:C.HIDE,AMB:C.AMB,BALLOONS:C.BALLOONS,LAMPS:C.LAMPS,
 CAM:[[0,'wide',{x:150}]],PROPS:[],FRAMES:Math.round((ta+7)*30)};
