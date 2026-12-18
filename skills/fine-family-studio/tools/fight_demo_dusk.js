// dusk: the street lamps flicker on and the shop windows light up one by one while Fine waits by the cafe
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:90,vil:300}});
C.hide('vil',0);C.idle('ins',0);C.weather(0,{dusk:1});C.add('pip',200,-1);C.go('pip',3,130);C.openSign(1,1,[6]);
module.exports={TITLE:'',SUB:null,WINNER:'',SLOW:null,start:{ins:90,vil:300},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,HIDE:C.HIDE,AWAY:C.AWAY,WEATHER:C.WEATHER,OPENSIGN:C.OPENSIGN,
 CAM:[[0,'wide',{x:120}]],PROPS:[],FRAMES:11*30};
