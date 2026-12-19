// Scene 7 (5:24-6:14): 7.1 badge up, "You're under arrest" exchange; F1 round one (one heavy hit): Fine's dash and
// straight right, Krell sidesteps, the fire catches him; Fine launched across the cobbles; 7.3 Pip behind the fruit cart.
const L=require('./lib.js');
const sc=L.scene(7,{x:{ins:76,vil:160}});const C=sc.C;
C.add('pip',22,1,'scared',{show:39});C.prop('fruitcart',30);
C.mood('ins',0,'neutral');C.mood('vil',0,'neutral');C.move('ins',2.6,'tiphat');   // the badge
C.mood('ins',10,'angry');C.mood('vil',13.4,'happy');C.mood('ins',16,'angry');
C.cores([[0,0xff5a2a]]);C.guard('vil',19);C.guard('ins',20);  // F1 stare-down, the red core lights
C.dash('ins',20.6,136);   // R6 round one, on the beat: jab slipped, low kick checked, cross caught, knee while he holds him
C.strike(sc.on(21.3,'punch'),'ins','punch',{res:'dodge'});C.strike(sc.on(21.75,'kick'),'ins','kick',{res:'block'});
const tcat=C.strike(22.55,'ins','cross',{res:'catch'});   // the follow-up cross: Krell catches the fist and holds him there...
C.strike(sc.on(23.2,'knee'),'vil','knee',{g:2});C.breath(23.6,'vil',{g:3});   // ...and the fire cone catches him point-blank                                  // the fire cone catches him mid-step
// R7: the blast throws him into the bank: he hits the frontage, the wall breaks round him, and the storey above comes down
const rel=+(25+.62*1.3).toFixed(3),land=+(rel+.5).toFixed(3);C.move('vil',25,'blast',1);C.EV.push([+(25+.15*1.3).toFixed(3),'charge',1,'vil',0]);C.EV.push([rel,'zap',3,'vil',0]);
C.S.ins.push([rel,'m','fall',58,1,1]);C.X.ins=58;C.FLY.push({who:'ins',t0:rel,t1:land,x0:136,x1:58,air:14});
C.EV.push([rel,'hit',3,'vil',0,'nokb',1,'ins']);C.EV.push([land,'fall',3,'vil',0,'slam']);
C.SMASH.push({t:+(land-.06).toFixed(3),x:41,w:56,h:116,ix:50,iy:-22,dir:-1,power:2});   // the storeys above the hole lose support and come down (matter.js rubble)
C.mood('ins',25.5,'sad');C.turn('vil',30);C.mood('vil',31,'neutral');
C.mood('pip',40,'scared');C.mood('pip',44,'sad');
// camera (shot list 7.1, F1, 7.3): two-shot for the arrest exchange; the fight tracks them, a face cut on Krell as he catches the fist,
// wide for the launch so the whole flight reads; Pip's reaction single behind the fruit cart
C.shot(0,'two',{a:'ins',b:'vil'});C.shot(19,'two',{a:'ins',b:'vil',z:1.5});C.shot(21.3,'track',{a:'ins',b:'vil',ok:1});
C.shot(+(tcat-.05).toFixed(2),'face',{who:'vil',ok:1});C.shot(23.45,'track',{a:'ins',b:'vil',ok:1});C.shot(24.8,'wide',{ok:1});
C.shot(sc.at(40),'single',{who:'pip',ok:1});
sc.talk();
module.exports=L.out(sc,{LOC:'street',STREET:'square',RUIN:L.ruin(2),GPROPS:[],SPECX:{ins:{x:['bbadge']},pip:{hat:'paperhat',hatc:0xe6e1d3,x:['cbadge']}},
  DAMAGE:[[23.7,'ins','scorch']]});
