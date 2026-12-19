// Scene 1 (0:00-0:22): cold open, the ending glimpse. Clock Tower street, midnight storm. Fine kneels in a puddle,
// rises, takes out the watch (1.2 insert: CLICK, gold ring, the hand ticks back at 0:13); Krell's visor glows far behind.
const L=require('./lib.js');
const sc=L.scene(1,{x:{ins:112,vil:222}});const C=sc.C;
C.weather(0,{night:1,rain:1,storm:1});
C.mood('ins',0,'sad');C.move('ins',0,'crouch',.22);           // ~4.5 s kneel in the puddle
C.mood('vil',0,'angry');C.guard('vil',0);
C.mood('ins',5,'angry');C.guard('ins',6.2);                 // rises, squares up
C.insert(10,15.5,{click:12.6,after:-1,s0:20,rain:true});    // 1.2: thumb on the crown, CLICK, ring, the hand runs back
C.guard('ins',16);C.mood('ins',16,'angry');C.mood('vil',16.5,'surprised');C.mood('vil',18.5,'angry');
// camera, from the shot list
C.shot(0,'push',{who:'ins',z0:1,z1:1.1,d:13});
sc.talk();
module.exports=L.out(sc,{LOC:'street',STREET:'plaza',RUIN:L.ruin(2),DAMAGE:[[0,'ins','dent'],[0,'ins','scorch']],SPECX:{ins:{x:['bbadge']}}});
