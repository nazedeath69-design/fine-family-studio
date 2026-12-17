// ~22 s weather demo on the street, no fight: clear morning -> leaves blowing -> rain -> thunderstorm (lightning + thunder,
// no camera shake) -> fog -> snow at night. Fine and a passer-by react; pigeons scatter. Checks every weather state reads.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:110,vil:300}});
C.hide('vil',0);C.mood('ins',0,'neutral');C.idle('ins',0);C.pigeons(70,150,196);
C.add('stu',260,-1,'neutral');C.go('stu',.5,180);
C.lamps(84,196);C.weather(0,{dawn:1}).weather(1.5,{}).weather(3,{leaves:1}).weather(6.5,{rain:1}).weather(10,{rain:1,storm:1}).weather(14.5,{fog:1}).weather(16.5,{dusk:1}).weather(19,{snow:1,night:1});
C.mood('ins',6.6,'sad').mood('ins',10.2,'scared').mood('ins',18.2,'happy');
C.go('ins',12,90);C.go('stu',12.5,40,1);C.go('ins',23,150);C.go('stu',24,110);
module.exports={TITLE:'WEATHER',SUB:null,WINNER:'',SLOW:null,start:{ins:110,vil:300},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,HIDE:C.HIDE,
 PIGEONS:C.PIGEONS,WEATHER:C.WEATHER,LAMPS:C.LAMPS,CAM:[[0,'wide',{x:120}]],PROPS:[],FRAMES:28*30};
