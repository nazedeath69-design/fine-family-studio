// Scene 3 (0:32-2:00): breakfast in the kitchen. 3.1 master, 3.2 watch insert (stutters back once), 3.3 "Before weather".
const L=require('./lib.js');
const sc=L.scene(3,{x:{ins:103,vil:400}});const C=sc.C;
C.add('min',56,1,'happy');C.prop('stove',40);
C.cook('min',0,26.6,-1);C.cook('min',31,50.1,-1);   // at the stove: stir, a toss every few seconds, steam; she turns to the table for her lines
C.add('gra',153,-1,'neutral');C.add('pip',275,-1,'excited');
C.sit('ins',0,103);C.sit('gra',0,153);C.readPaper('gra',1,153,38);   // Gramps half-listening behind the paper
C.mood('ins',0,'neutral');
// Pip bursts in (door slam 0:47) in his paper detective hat and cardboard badge
C.go('pip',14.6,186,true);C.mood('pip',14.6,'excited');
C.mood('ins',17.8,'happy');C.mood('min',26.9,'happy');C.mood('pip',33,'neutral');
// 3.2: the watch stutters and ticks back once; Gramps watches it over the paper
C.insert(40,50,{after:-1,s0:20});C.mood('gra',40,'confused');
// 3.3: "Before weather" - the comic beat lands wide, everyone stops on the record scratch (1:37.8)
C.mood('min',50.3,'happy');C.mood('ins',53.4,'neutral');C.mood('gra',56.8,'neutral');C.mood('min',61.2,'happy');
C.mood('gra',63.6,'happy');['min','ins','pip'].forEach(id=>C.mood(id,65.8,'confused'));
C.mood('min',70,'happy');C.mood('pip',72,'happy');C.mood('ins',74,'neutral');
// out the door for school: Fine stands, Pip follows
C.mood('ins',76,'happy');C.go('ins',78,250);C.go('pip',79,262);C.mood('pip',78.4,'excited');   // R7: "Come on, partner. We'll be late." (76.2) starts the exit
sc.talk();
module.exports=L.out(sc,{LOC:'kitchen',SPECX:{ins:{x:['bbadge']},pip:{hat:'paperhat',hatc:0xe6e1d3,x:['cbadge']}}});
