// ~14 s look test for One Turn: noon, the sky cracks over the rooftops, light stairs fold down, Krell walks down them,
// two Keepers march in behind Fine with lantern beams, the stairs fold away, Fine turns and knocks one Keeper apart.
const {Choreo,HT}=require('./fight_choreo.js');
const C=Choreo({x:{ins:62,vil:215}});
C.mood('ins',0,'surprised').mood('vil',0,'angry');C.guard('ins',0);
C.sky(215,13,1.0,{dir:-1,t1:9.0});                          // 5.2: the crack opens, the steps fold down
C.descend('vil',3.3,6.8);                                    // the Sovereign walks down into the square
C.add('kp1',-22,1,'angry',{show:6.4}).add('kp2',-34,1,'angry',{show:6.9});
C.go('kp1',6.5,30);C.go('kp2',7.0,6);                       // stiff march in from behind him
C.beam('kp1',7.6,12.6,{sweep:.25}).beam('kp2',8.0,12.6,{sweep:.2});
C.mood('ins',8.2,'angry');C.turn('ins',9.6);C.go('ins',10.0,46);   // Fine turns on the nearest Keeper
C.move('ins',10.9,'punch');C.EV.push([11.12,'kphit',2,'ins',0]);
C.move('kp1',11.12,'hurt');C.scrap('kp1',11.3);              // it falls apart
C.mood('vil',11.6,'surprised');C.guard('ins',11.8);
['ins','vil','kp1','kp2'].forEach(id=>C.S[id].sort((a,b)=>a[0]-b[0]));C.EV.sort((a,b)=>a[0]-b[0]);
module.exports={TITLE:'ONE TURN',SUB:'keepers look test',WINNER:'',VILSPEC:'krl',WATCH:1,start:{ins:62,vil:215},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,
 KBEAM:C.KBEAM,SCRAP:C.SCRAP,SNAPHIDE:C.SNAPHIDE,SKYCRACK:C.SKYCRACK,STAIRWALK:C.STAIRWALK,SHOW:C.SHOW,HIDE:C.HIDE,SLOW:null,CAM:[[0,'wide']],MUSIC:[[0,'suspense',-4]],AMBI:['amb_street',-12],FRAMES:420};
