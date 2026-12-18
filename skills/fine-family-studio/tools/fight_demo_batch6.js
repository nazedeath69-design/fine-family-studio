// Batch 6 showcase (cycles 87-99): a busy autumn street morning - window cleaner, hopscotch, cafe table,
// stumble, reflection check, leaf whirl in a gust (awnings ripple), ball pass and trap, skateboarder carving round Gramps.
const {Choreo}=require('./fight_choreo.js');
const C=Choreo({x:{ins:-40,vil:300}});
C.hide('vil',0);C.hide('ins',0);C.weather(0,{leaves:1});
C.add('cle',200,-1);const tc=C.cleanWindow('cle',.3,166,7);C.go('cle',tc+.3,262);C.hide('cle',tc+3.4);           // squeegees the soapy window clean
C.add('pip',12,1,'happy');C.hopscotch('pip',.6,20,1);         // hopscotch on the left pavement
C.add('min',70,1);C.cafeSit('min',.4,96,1,26);                // coffee at the cafe table
C.add('may',255,-1,'neutral',{show:2,lane:1});C.go('may',2,206);C.stumble('may',3.2);C.go('may',5,-25);C.hide('may',12);
C.add('gra',228,-1);C.preen('gra',10.5,166);                   // checks himself in the clean glass, sets the hat straight
C.leafWhirl(8.6,52,1);                                        // gust: leaves spiral round pip, awnings flap
C.add('bri',-20,1,'happy',{show:14,lane:-1});C.go('bri',14,64);C.passBall('pip','bri',17.2);
C.add('dot',-18,1,'happy',{show:22});C.skate('dot',22,-18,272,{carve:166});
module.exports={TITLE:'',SUB:null,WINNER:'',SLOW:null,start:{ins:-40,vil:300},S:C.S,MOOD:C.MOOD,EV:C.EV,EXTRA:C.EXTRA,HIDE:C.HIDE,AWAY:C.AWAY,WEATHER:C.WEATHER,
 GUSTS:C.GUSTS,WINCLEAN:C.WINCLEAN,HOPSCOTCH:C.HOPSCOTCH,CAFESET:C.CAFESET,ROLLBALLS:C.ROLLBALLS,
 LANES:C.LANES,
 CAM:[[0,'wide',{x:120}],[11,'single',{who:'gra',x:172}],[21,'wide',{x:120}]],PROPS:[],MUSIC:[[0,'street_day',-3]],AMBI:['amb_street',0],FRAMES:30*30};   // wide street / single on Gramps at the glass / wide for the pass and the skater
