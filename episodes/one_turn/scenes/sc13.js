// Scene 13 (12:04-12:29): Pip's bedroom, night, rain on the window. Hat on, slingshot in his pocket, and out he goes.
const L=require('./lib.js');
const sc=L.scene(13,{x:{ins:400,vil:400}});const C=sc.C;
C.weather(0,{night:1});C.hide('ins',0);C.hide('vil',0);
C.add('pip',60,1,'sad');
C.mood('pip',4.6,'neutral');   // R9: after "Everyone gets to help... but me."
C.go('pip',5,184);C.mood('pip',9,'angry');   // to the desk: the slingshot
C.go('pip',12,88);C.move('pip',15,'jump',1);C.lift('pip',[[15.1,0],[15.9,-30]],{glow:false});C.hide('pip',16);   // up onto the sill and out of the window (x 88)
sc.talk();
module.exports=L.out(sc,{LOC:'bedroom',BREATHE:['pip'],HOLDS:[{who:'pip',k:'slingshot',t0:10}],SPECX:{pip:{hat:'paperhat',hatc:0xe6e1d3,x:['cbadge']}}});
