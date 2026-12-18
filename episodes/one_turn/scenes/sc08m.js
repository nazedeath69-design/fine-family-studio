// Scene 8, memory (6:26-6:31): 8.2 the family living room years ago. Young Gramps to young Fine: "Only when there's no other way."
const L=require('./lib.js');
const sc=L.scene(8,{x:{ins:400,vil:400},win:[12,17]});const C=sc.C;
C.hide('ins',0);C.hide('vil',0);
C.add('ygr',104,1,'neutral');C.add('yfi',128,-1,'neutral');
C.mood('yfi',2.5,'sad');
sc.talk();
module.exports=L.out(sc,{LOC:'livingroom',MEMORY:[[0,5]]});
