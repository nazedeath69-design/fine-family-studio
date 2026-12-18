// Scene 7 (5:24-6:14): 7.1 badge up, "You're under arrest" exchange; F1 round one (one heavy hit): Fine's dash and
// straight right, Krell sidesteps, the fire catches him; Fine launched across the cobbles; 7.3 Pip behind the fruit cart.
const L=require('./lib.js');
const sc=L.scene(7,{x:{ins:76,vil:160}});const C=sc.C;
C.add('pip',22,1,'scared',{show:39});C.prop('fruitcart',30);
C.mood('ins',0,'neutral');C.mood('vil',0,'neutral');C.move('ins',2.6,'tiphat');   // the badge
C.mood('ins',10,'angry');C.mood('vil',13.4,'happy');C.mood('ins',16,'angry');
C.cores([[0,0xff5a2a]]);C.guard('vil',19);C.guard('ins',20);  // F1 stare-down, the red core lights
C.dash('ins',21.5,136);C.move('ins',22,'punch');C.move('vil',22,'dodge');
C.breath(23.6,'vil',{g:3});                                  // the fire cone catches him mid-step
C.blast(25,'vil',{g:3,launch:true});                         // launched across the cobbles
C.mood('ins',25.5,'sad');C.turn('vil',30);C.mood('vil',31,'neutral');
C.mood('pip',40,'scared');C.mood('pip',44,'sad');
sc.talk();
module.exports=L.out(sc,{LOC:'street',GPROPS:[],SPECX:{ins:{x:['bbadge']},pip:{hat:'paperhat',hatc:0xe6e1d3,x:['cbadge']}},
  DAMAGE:[[23.7,'ins','scorch']]});
