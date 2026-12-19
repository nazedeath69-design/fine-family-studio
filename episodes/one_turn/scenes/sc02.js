// Scene 2 (0:22-0:32): the bridge. "That morning." Clear morning street under the clock, pigeons, the town waking.
const L=require('./lib.js');
const sc=L.scene(2,{x:{ins:400,vil:400}});const C=sc.C;
C.weather(0,{dawn:1});C.pigeons(70,96,180);
C.hide('ins',0);C.hide('vil',0);
C.add('cle',-20,1,'happy');C.go('cle',0.5,260);C.lane('cle',0,-1,.01);   // R9: crosses on the back lane              // a clerk crosses to open the shop
sc.talk();
module.exports=L.out(sc,{LOC:'street',STREET:'home',TITLE:'That morning.'});
