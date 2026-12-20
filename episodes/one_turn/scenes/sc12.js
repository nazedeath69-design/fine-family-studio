// Scene 12 (10:54-12:04): kitchen, evening, first raindrops. 12.1 the Chef brings soup; Brick's 4th bowl ("Sorry. It's
// very good soup."). 12.2 Dot's plan with the salt shakers. 12.3 "I go alone." Pip at the doorway: "Can I-" "No."
// 12.4 Gramps: "...Standing *with* someone."
const L=require('./lib.js');
const sc=L.scene(12,{x:{ins:103,vil:400}});const C=sc.C;
C.weather(0,{dusk:1});   // no rain indoors: it would fall inside the room
C.add('gra',153,-1,'neutral');C.add('min',72,1,'neutral');C.add('dot',190,-1,'neutral');   // R15: 4 px clear of Brick
C.add('bri',224,-1,'happy');
C.add('che',290,-1,'happy');C.add('pip',290,-1,'neutral',{show:55});
C.PROPS.push({k:'soupot',x:121,y:3,z:20},{k:'bowls',x:138,y:3,z:20});   // on the table (top ~20 px up)
C.sit('ins',0,103);C.sit('gra',0,153);
C.go('che',0.5,186);C.mood('che',3,'happy');C.go('che',9,290);   // brings the soup and goes
C.mood('gra',10.2,'sad');C.mood('ins',12.7,'sad');C.mood('min',15.7,'happy');C.mood('gra',17.8,'neutral');   // R16: 3.2 s sooner, Gramps speaks as the Chef leaves   // R9: "You haven't touched your soup, son."
C.mood('min',27.55,'happy');C.mood('gra',27.65,'happy');C.mood('ins',27.8,'happy');   // R9: the family smiles at Brick's 4th bowl
C.mood('bri',24,'embarrassed');C.mood('dot',28.3,'excited');C.mood('min',41,'angry');C.mood('dot',46,'excited');
C.mood('ins',57,'angry');C.go('pip',56,246);C.mood('pip',61,'excited');C.mood('pip',62.4,'sad');
C.mood('gra',63,'sad');C.mood('ins',66,'sad');C.mood('min',66,'sad');
// camera, from the shot list
C.shot(0,'wide');C.shot(34,'two',{a:'dot',b:'bri',z:1.8,ok:1});C.shot(44,'wide');C.shot(60,'push',{who:'gra',z0:1.8,z1:1.95,d:10});
sc.talk();
module.exports=L.out(sc,{LOC:'kitchen',HOLDS:[{who:'bri',k:'bowls',t0:12},{who:'dot',k:'saltshakers',t0:30}],
  DAMAGE:[[0,'ins','bandage']],SPECX:{ins:{x:['bbadge']},pip:{hat:'paperhat',hatc:0xe6e1d3,x:['cbadge']}}});
