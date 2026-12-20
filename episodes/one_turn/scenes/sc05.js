// Scene 5 (3:14-4:34): noon in the square. 5.1 the Clerk's backwards-pigeon gag, 5.2 12:00 with no chime - the sky cracks,
// light stairs fold down, 5.3 Krell walks down ("Citizens..."), 5.4 gravity core floats the Guard, 5.5 the visor scan.
const L=require('./lib.js');
const sc=L.scene(5,{x:{ins:-20,vil:400}});const C=sc.C;
C.weather(0,{});C.pigeons(186,204);
C.add('min',68,1,'neutral');C.add('cle',150,-1,'confused');C.add('dot',-36,1,'happy');C.add('gua',290,-1,'neutral');
C.go('ins',0,42);C.go('dot',.3,14);   // R17 match cut: in stride from frame 0, as they left sc04. R15: a 2-4 px gap between the three (they overlapped)
C.mood('ins',3,'neutral');C.mood('dot',8,'confused');
C.mood('min',9,'confused');C.mood('cle',12.4,'embarrassed');
C.go('cle',18,262);C.lane('cle',18,-1,.8);   // R9: steps to the back lane as he leaves                                          // he hurries off before the noon bell
C.weather(26,{leaves:1});                                    // 5.2: the wind rises
C.sky(230,13,28,{dir:-1});['ins','min','dot'].forEach(id=>C.mood(id,28.5,'surprised'));
C.descend('vil',40,45);C.mood('vil',40,'neutral');           // 5.3: he walks down the light stairs, lands at x 130
C.mood('ins',45,'angry');C.guard('ins',46);C.mood('min',46,'scared');C.mood('dot',46,'scared');
// 5.3b "...I have come to save you." - and he shows what that means: bolts into the clockmaker's, the shopfront glass, the Fine Print
// upper floor over the family's heads, and the cobbles. Walls hole and drop masonry (no building falls), fires take hold: the city is
// burning before anyone throws a punch (RUIN from the first hit, carried into every later outdoor scene).
C.turn('vil',48.7);C.wreck('vil',49.2,{x:192,y:-94,power:.8});C.wreck('vil',50.4,{x:175,y:-42,power:.9});
C.turn('vil',51.3);C.wreck('vil',51.8,{x:24,y:-94,power:.8,dir:-1});['ins','min','dot'].forEach(id=>C.mood(id,52,'scared'));
C.move('vil',52.6,'gcast',1);C.KBLAST.push({who:'vil',t0:52.9,t1:53.3,x:96,y:4});C.CRASH.push({t:53.02,x:96,y:4,big:1,ground:1});   // the last bolt craters the cobbles at their feet
C.go('gua',54,148);C.mood('gua',56,'angry');                 // 5.4: the Guard with the clipboard
C.lift('gua',[[61,0],[63,-52],[80,-52]],{by:'vil'});   // floats up onto the lamppost (x 147, 52 px; R14: a real post under his feet)
C.mood('gua',61.5,'scared');C.mood('gua',64,'embarrassed');
C.scan('vil','ins',70,{dur:3.4});C.mood('vil',73.5,'surprised');C.mood('vil',75,'neutral');   // 5.5: ping
// camera, from the shot list
C.shot(0,'wide');C.shot(45,'low',{who:'vil',z0:2.2,z1:1.4,d:3.5,ok:1});C.shot(48.4,'wide',{ok:1});C.shot(70,'two',{a:'vil',b:'ins',z:1.5});
sc.talk();
module.exports=L.out(sc,{LOC:'street',STREET:'square',LAMPS:[[147,52]],HOLDS:[{who:'min',k:'camera',t0:0},{who:'gua',k:'paper',t0:54}],
  SPECX:{ins:{x:['bbadge']}}});
