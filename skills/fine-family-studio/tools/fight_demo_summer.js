// summer street: low-angle reveal of Fine, a dog walker passes (the dog barks), Fine posts a letter, then a wide shot with traffic and birds.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:100,vil:300}});
C.hide('vil',0);C.weather(0,{summer:1});C.prop('mailbox',140);
C.idle('ins',0);C.mood('ins',0,'happy');
C.add('tou',260,-1,'happy');C.dog('tou',{col:'#c8a060'});C.go('tou',1.2,165);C.bark('tou',5.0);C.go('tou',6.2,-30);
const tl=C.postLetter('ins',6.0,140);
C.shot(0,'low',{who:'ins',lead:10,d:3.5});
C.shot(10.5,'wide',{x:120});
C.go('ins',tl+1.5,60);C.add('stu',230,-1);C.go('stu',11.5,180);C.honk(13.2,190);C.traffic(11,18,{every:4});C.birds(12.5,1,6);
module.exports={TITLE:'',SUB:null,WINNER:'',SLOW:null,start:{ins:100,vil:300},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,HIDE:C.HIDE,WEATHER:C.WEATHER,PROPS:C.PROPS,
 DOGS:C.DOGS,MAILPOST:C.MAILPOST,TRAFFIC:C.TRAFFIC,FLOCKS:C.FLOCKS,CAM:C.CAM,FRAMES:18*30};
