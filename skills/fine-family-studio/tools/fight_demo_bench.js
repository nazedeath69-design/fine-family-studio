// prop test: Gramps Otto walks to the bench and sits; Fine joins him on the other half, they chat,
// then Fine gets up and walks off. Checks seat placement, sit/stand easing and walking in front of furniture.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:40,vil:300}});
C.hide('vil',0);C.idle('ins',0);C.prop('bench',150);C.prop('trashcan',196);
C.add('gra',235,-1,'happy');C.gust(6.5,1);C.gust(10.5,-1);const ts=C.sitOn('gra',.5,150);
const tf=C.sitOn('ins',1.5,150,{seat:11});C.look(tf+.6,141);C.weather(0,{leaves:1});
C.go('ins',tf+5,60);C.look(tf+5.3,60);
module.exports={TITLE:'BENCH',SUB:null,WINNER:'',SLOW:null,start:{ins:40,vil:300},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,HIDE:C.HIDE,WEATHER:C.WEATHER,
 CAM:[[0,'wide',{x:140}]],PROPS:C.PROPS,GUSTS:C.GUSTS,FRAMES:Math.round((tf+8)*30)};
