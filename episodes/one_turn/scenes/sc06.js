// Scene 6 (4:34-5:24): 6.1 the Keepers march; Brick holds the iron gate for the crowd while Dot counts; 6.2 through
// Mina's lens the gauntlet flickers white for 2 s (the tell), and she lowers the camera.
const L=require('./lib.js');
const sc=L.scene(6,{x:{ins:30,vil:150}});const C=sc.C;
C.weather(0,{leaves:1});
C.add('bri',74,1,'angry');C.add('dot',96,-1,'excited');C.add('min',14,1,'scared');
C.add('kp1',262,-1,'angry',{show:0});C.add('kp2',280,-1,'angry',{show:0});
C.add('stu',190,-1,'scared');C.add('tou',214,-1,'scared');   // the crowd runs out through the gate
C.go('stu',1,-40,true);C.go('tou',2.2,-40,true);
C.guard('ins',0);C.mood('ins',0,'angry');C.mood('vil',0,'neutral');C.guard('bri',0.5);
C.go('kp1',2,200);C.go('kp1',13.2,104);const g1=C.strike(sc.at(18)-L.lead('haymaker'),'kp1','haymaker',{to:'bri',res:'block',g:2}),g2=C.strike(sc.at(19.4)-L.lead('punch'),'kp1','punch',{to:'bri',res:'block',g:2});C.go('kp1',21,200);   // R6: the Keeper pounds the gate twice; Brick braces through the bars
C.go('kp2',2.6,222);C.beam('kp1',8,20,{sweep:.2});C.beam('kp2',9,20,{sweep:.15});
C.mood('bri',3,'embarrassed');C.mood('bri',6,'angry');C.mood('dot',12,'excited');C.mood('bri',21,'sad');
C.cores([[0,0xff5a2a],[38.5,0xff5a2a]]);                     // 6.2: the core-swap tell, white for 2 s, back to red
C.mood('min',36,'neutral');C.mood('min',45,'confused');
sc.talk();
module.exports=L.out(sc,{LOC:'street',RUIN:L.ruin(2),OVERLOOK:{t0:0,t1:3,day:1},GATE:{x:74,open:[[0,1]],hits:[g1,g2]},VIEWFINDER:[[36,45]],
  HOLDS:[{who:'min',k:'camera',t0:0},{who:'dot',k:'book',t0:0}],SPECX:{ins:{x:['bbadge']}}});
