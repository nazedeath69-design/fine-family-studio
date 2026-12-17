// ~14 s social demo, no fight: Dot walks up and waves, Fine and Dot shake hands, Brick arrives and high-fives Fine,
// Fine points at the clock shop, Brick shrugs, Dot nods. Checks greeting spacing, facing and timing.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:110,vil:300}});
C.hide('vil',0);C.mood('ins',0,'happy');C.idle('ins',0);C.pigeons(40,200);C.lamps(84,196);C.traffic(1,12,{every:5});C.birds(2,1);C.cyclist('stu',6.6,-40,290);
C.add('dot',-25,1,'happy',{show:.2});C.go('dot',.3,62);C.move('dot',2.2,'wave');C.greet('ins','dot',2.5,'tiphat');C.DIR.ins=1;
C.go('dot',3.6,74);const th=C.greet('ins','dot',4.6,'handshake');
C.add('bri',265,-1,'happy',{show:5});C.go('bri',5.1,148,1);C.DIR.ins=1;C.idle('ins',th+.1);
const tf=C.greet('ins','bri',8.6,'highfive');
C.DIR.ins=1;C.move('ins',tf+.3,'point');C.look(tf+.4,190);C.move('bri',tf+.9,'shrug');C.move('dot',tf+1.2,'nod');C.go('dot',+(tf+2.4).toFixed(2),86);const th2=C.greet('dot','ins',+(tf+3.4).toFixed(2),'hug');
module.exports={TITLE:'HELLO',SUB:null,WINNER:'',SLOW:null,start:{ins:110,vil:300},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,HIDE:C.HIDE,
 PIGEONS:C.PIGEONS,TRAFFIC:C.TRAFFIC,FLOCKS:C.FLOCKS,RIDERS:C.RIDERS,LAMPS:C.LAMPS,CAM:[[0,'wide',{x:120}]],PROPS:[],FRAMES:Math.round((th2+2.4)*30)};
