// sunny street afternoon: ice cream cart with a queue, a kid chases a rolling ball, Pip slips on a banana peel, a car honks; then an over-the-shoulder chat between Fine and Dot.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:150,vil:300}});
C.hide('vil',0);C.weather(0,{summer:1});C.idle('ins',0);C.mood('ins',0,'happy');
C.add('che',40,1,'happy');C.vendor(40,'che');
C.add('tou',230,-1,'happy');C.add('dot',200,-1,'happy');C.iceCream(['tou','dot'],.4,120);
C.add('stu',235,-1,'happy');C.chaseBall('stu',3,180,212);
C.add('pip',-20,1,'happy');C.slipPeel('pip',5,100);
C.traffic(2,22,{every:5});C.honk(9.5,150);
C.shot(0,'wide',{x:120});
C.go('dot',11.2,175);C.go('ins',11,150);C.look(12,175);
C.shot(12,'ots',{a:'ins',b:'dot',ok:true});C.EV.push([12.6,'talk',1,'ins',0,2]);C.EV.push([15,'talk',1,'dot',0,1.8]);
module.exports={TITLE:'',SUB:null,WINNER:'',SLOW:null,start:{ins:150,vil:300},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,HIDE:C.HIDE,WEATHER:C.WEATHER,PROPS:C.PROPS,
 VENDOR:C.VENDOR,CONES:C.CONES,ROLLBALLS:C.ROLLBALLS,TRAFFIC:C.TRAFFIC,CAM:C.CAM,FRAMES:18*30};
