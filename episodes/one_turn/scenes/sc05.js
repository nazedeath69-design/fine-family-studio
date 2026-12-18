// Scene 5 (3:14-4:34): noon in the square. 5.1 the Clerk's backwards-pigeon gag, 5.2 12:00 with no chime - the sky cracks,
// light stairs fold down, 5.3 Krell walks down ("Citizens..."), 5.4 gravity core floats the Guard, 5.5 the visor scan.
const L=require('./lib.js');
const sc=L.scene(5,{x:{ins:-20,vil:400}});const C=sc.C;
C.weather(0,{});C.pigeons(186,204);
C.add('min',62,1,'neutral');C.add('cle',150,-1,'confused');C.add('dot',-36,1,'happy');C.add('gua',290,-1,'neutral');
C.go('ins',1,40);C.go('dot',1.3,22);C.mood('ins',3,'neutral');C.mood('dot',8,'confused');
C.mood('min',9,'confused');C.mood('cle',12.4,'embarrassed');
C.go('cle',18,262);                                          // he hurries off before the noon bell
C.weather(26,{leaves:1});                                    // 5.2: the wind rises
C.sky(230,13,28,{dir:-1});['ins','min','dot'].forEach(id=>C.mood(id,28.5,'surprised'));
C.descend('vil',40,45);C.mood('vil',40,'neutral');           // 5.3: he walks down the light stairs, lands at x 130
C.mood('ins',45,'angry');C.guard('ins',46);C.mood('min',46,'scared');C.mood('dot',46,'scared');
C.go('gua',54,148);C.mood('gua',56,'angry');                 // 5.4: the Guard with the clipboard
C.lift('gua',[[61,0],[63,-44],[80,-44]],{by:'vil'});   // floats up onto the lamppost (x 148)C.mood('gua',61.5,'scared');C.mood('gua',64,'embarrassed');
C.scan('vil','ins',70,{dur:3.4});C.mood('vil',73.5,'surprised');C.mood('vil',75,'neutral');   // 5.5: ping
sc.talk();
module.exports=L.out(sc,{LOC:'street',HOLDS:[{who:'min',k:'camera',t0:0},{who:'gua',k:'paper',t0:54}],
  SPECX:{ins:{x:['bbadge']}}});
