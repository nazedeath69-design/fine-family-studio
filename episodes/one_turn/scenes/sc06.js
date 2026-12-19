// Scene 6 (4:34-5:24): 6.1 the Keepers march; Brick holds the iron gate for the crowd while Dot counts; 6.2 through
// Mina's lens the gauntlet flickers white for 2 s (the tell), and she lowers the camera.
const L=require('./lib.js');
const sc=L.scene(6,{x:{ins:30,vil:150}});const C=sc.C;
C.weather(0,{leaves:1});
C.add('bri',74,1,'angry');C.add('dot',96,-1,'excited');C.add('min',14,1,'scared');
C.add('kp1',262,-1,'angry',{show:0});C.add('kp2',280,-1,'angry',{show:0});
C.add('stu',190,-1,'scared');C.add('tou',214,-1,'scared');   // the crowd runs out through the gate
C.go('stu',1,-40,true);C.go('tou',2.2,-40,true);C.lane('stu',0,-1,.01);C.lane('tou',0,-.5,.01);   // R9: crowd on two back lanes
C.guard('ins',0);C.mood('ins',0,'angry');C.mood('vil',0,'neutral');C.guard('bri',0.5);
C.go('kp1',2,200);C.go('kp1',9,108);const lk=(m,o)=>+(sc.at(o)-L.lead(m)).toFixed(3),g1=sc.at(18),g2=sc.at(19.4),g3=sc.at(20.6);   // blows on the BARS, not on Brick: plain moves (no contact solving pulls the Keeper into him)
C.move('kp1',lk('haymaker',18),'haymaker');C.move('bri',+(g1-.3).toFixed(3),'block');C.move('kp1',lk('punch',19.4),'punch');C.move('bri',+(g2-.3).toFixed(3),'block');
C.move('bri',lk('punch',20.6),'punch');C.move('kp1',g3,'hurt',1.2);   // Brick punches back through the bars; the Keeper staggers
C.go('kp1',21.6,200);   // Brick shoves a fist back through the bars: it staggers off
C.go('dot',16.2,46);C.shot(0,'wide');C.shot(16.6,'two',{a:'bri',b:'kp1',z:1.45,ok:1});C.shot(26.8,'wide');   // R6: Dot steps clear; the camera goes in on the gate fight   // R6: the Keeper pounds the gate twice; Brick braces through the bars
C.go('kp2',2.6,222);C.beam('kp1',8,20,{sweep:.2});C.beam('kp2',9,20,{sweep:.15});
C.mood('bri',3,'embarrassed');C.mood('bri',6,'angry');C.mood('dot',12,'excited');C.mood('bri',21,'sad');
C.cores([[0,0xff5a2a],[38.5,0xff5a2a]]);                     // 6.2: the core-swap tell, white for 2 s, back to red
C.mood('min',36,'neutral');C.mood('min',45,'confused');
sc.talk();
module.exports=L.out(sc,{LOC:'street',STREET:'gate',RUIN:L.ruin(2),OVERLOOK:{t0:0,t1:3,day:1},GATE:{x:74,open:[[0,1]],hits:[g1,g2,g3]},VIEWFINDER:[[36,45]],
  HOLDS:[{who:'min',k:'camera',t0:0},{who:'dot',k:'book',t0:0}],SPECX:{ins:{x:['bbadge']}}});
