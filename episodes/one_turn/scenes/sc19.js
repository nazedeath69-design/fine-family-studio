// Scene 19 (16:34-17:14): 19.1 Krell on one knee; the cracked visor projects his dying world into the rain. 19.2 "Thirty
// days..." 19.3 "Let us help." "Help?..." He climbs back up toward the light and is gone; the crack closes.
const L=require('./lib.js');
const sc=L.scene(19,{x:{ins:132,vil:176}});const C=sc.C;
C.weather(0,{night:1,rain:1});C.sky(232,13,-3,{dir:-1,t1:38});
C.move('vil',0,'crouch',.08);C.mood('vil',0,'sad');C.mood('ins',0,'neutral');
C.proj('vil',2,12);
C.mood('ins',24,'sad');C.mood('vil',30,'angry');C.mood('vil',36,'sad');
C.go('vil',30,134);C.STAIRWALK.push({who:'vil',t0:32,t1:37,x0:134,x1:230});C.hide('vil',36.95);   // back up the light stairs; the crack closes behind him
// camera, from the shot list
C.shot(0,'wide');C.shot(12,'push',{who:'vil',z0:1.6,z1:1.85,d:14});C.shot(26,'two',{a:'ins',b:'vil'});
sc.talk();
module.exports=L.out(sc,{LOC:'street',STREET:'plaza',RUIN:L.ruin(2),GSHATTER:{who:'vil',t:-6},DAMAGE:[[0,'ins','dent'],[0,'ins','scorch']],SPECX:{ins:{x:['bbadge']}}});
