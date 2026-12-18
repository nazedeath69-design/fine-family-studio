// morning street: the cafe card flips to OPEN, a car parks and the Mayor climbs out, Fine shakes hands with her,
// Dot runs up for a hug, then Fine holds the cafe door for Dot. Sunny, cloud shadows drift across.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:40,vil:300}});
C.hide('vil',0);C.idle('ins',0);C.add('may',165,-1);C.add('dot',12,1,'happy');
C.openSign(1,0,[1.2]);
const tf=C.parkCar('may',.6,175,-1,'#2f5f8a');
const t1=C.meet('ins','may',tf+.2,'handshake');
C.go('may',t1+.3,232);
const t2=C.meet('ins','dot',t1+.6,'hug');
const t3=C.holdDoor('ins','dot',t2+.4,117);
module.exports={TITLE:'',SUB:null,WINNER:'',SLOW:null,start:{ins:40,vil:300},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,HIDE:C.HIDE,AWAY:C.AWAY,WEATHER:C.WEATHER,
 OPENSIGN:C.OPENSIGN,PARK:C.PARK,CLOUDSHAD:{n:2,spd:6,a:.22},
 CAM:[[0,'wide',{x:120}]],PROPS:[],MUSIC:[[0,'street_day',-4]],AMBI:['amb_street',0],FRAMES:Math.ceil((t3+1.5)*30)};
