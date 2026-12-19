// Scene 8, part a (6:14-6:26): 8.1 Fine down on the cobbles in the smoke; his hand finds the watch, the thumb hesitates.
const L=require('./lib.js');
const sc=L.scene(8,{x:{ins:58,vil:150},win:[0,12]});const C=sc.C;
C.weather(0,{fog:1});   // smoke from the fire hangs over the square
C.move('ins',0,'fall',8);C.mood('ins',0,'sad');C.mood('vil',0,'neutral');C.turn('vil',0.1);   // already down; Krell faces away
C.insert(5,12,{after:-1,s0:20});                             // the watch, no click yet
// camera, from the shot list
C.shot(0,'floor',{who:'ins'});
sc.talk();
module.exports=L.out(sc,{LOC:'street',STREET:'square',RUIN:L.ruin(2,[[44,-34,22],[38,-76,20],[48,-100,14]]),DAMAGE:[[0,'ins','scorch']],SPECX:{ins:{x:['bbadge']}}});
