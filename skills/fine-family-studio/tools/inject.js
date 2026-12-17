/* ===== TEST RUN: "The Last Bell" 60s ===== */
SPECS.vil={mus:.9,vt:1,w:1.08,s:1.14,n:"Warden Tock",skin:0x8e86a8,hair:"none",hc:0x15101c,eye:0xff3a52,brow:0x15101c,lip:0x40283a,outfit:"coat",shirt:0x2b1f45,pants:0x15101f,shoe:0x15101f,hat:"tophat",hatc:0x1b1230,x:["sharp","bigbrow"],mc:0x15101c};
(function(){var _mk=mkItemImg;mkItemImg=function(k,open){var img;
 if(k==="sword"){img=new Img(10,40);part(img,[214,222,238],function(M){mCap(M,5,2,5,26,.9,1.2);},{hi:1,sh:1});part(img,[232,190,70],function(M){mRect(M,1,26,8,2);mRect(M,4,28,2,6);},{hi:1,sh:1});dpx(img,5,35,[232,190,70]);img.ox=5;img.oy=31;return img;}
 if(k==="blade"){img=new Img(16,56);part(img,[70,60,92],function(M){mPoly(M,[[8,1],[12,10],[11,38],[5,38],[4,10]]);},{hi:1,sh:1});part(img,[255,58,82],function(M){mRect(M,8,6,1,30);},{flat:1,noln:1});part(img,[40,30,56],function(M){mRect(M,2,38,12,3);mRect(M,6,41,4,10);},{hi:1,sh:1});img.ox=8;img.oy=46;return img;}
 if(k==="shield"){img=new Img(20,24);part(img,[84,120,190],function(M){mEll(M,10,12,8.5,10.5);},{hi:1,sh:2});part(img,[230,200,90],function(M){mEll(M,10,12,3.4,3.4);mRect(M,9,3,2,18);},{hi:1,sh:1});img.ox=6;img.oy=12;return img;}
 return _mk(k,open);};})();
var ARM={},TEST_LOG=[];
function armSet(id,k,on){var e=ents.filter(function(q){return q.id===id;})[0];if(!e)return;if(!ARM[id])ARM[id]={k:k,x:0,y:0,z:0,vx:0,vy:0,vz:0,holder:null,open:false};var it=ARM[id];if(on){it.holder=e;e.task={type:"item",it:it,st:2,t0:T,k:k,prev:"neutral",dur:999,kp:1};}else{it.holder=null;if(e.task&&e.task.it===it)e.task=null;}}
var TL={
 chars:["ins","min","pip","gra","dot","bri","vil","gua","che","tou"],
 // [t, x, dir, mood, face, extra]
 K:{
 ins:[[0,120,1,"sad","gloom",{sy:.8,ln:.45}],[6,100,1,"neutral",null],[8.7,100,1,"neutral","smug"],[11.4,100,1,"neutral","poker"],[14.5,100,1,"neutral","think"],[17.6,96,1,"neutral","poker"],[22.2,96,1,"neutral","think"],[22.6,100,1,"angry","stare"],[27.6,112,1,"angry","stare"],[34,118,1,"angry","stare"],[41.1,92,1,"surprised","dizzy",{ln:-.3}],[43,100,1,"angry","rage"],[44.8,112,1,"angry","fire"],[46.1,130,1,"angry","fire"],[48,122,1,"surprised","shock"],[49.5,120,1,"sad","gloom"],[51.8,120,1,"sad","sob",{sy:.8,ln:.45}]],
 min:[[6,135,-1,"happy",null],[14,135,-1,"happy","crylaugh"],[16,128,-1,"neutral",null],[17.8,122,1,"scared","nervous"],[25.6,122,1,"scared","panic"],[34,46,1,"scared","nervous"],[47.9,46,1,"surprised","shock"],[48.5,46,1,"sad","panic"],[50.5,46,1,"sad","sob"]],
 pip:[[6,45,1,"excited","bigjoy",{hop:1}],[7,95,1,"excited","bigjoy",{hop:1}],[8.8,84,1,"sad","pout"],[11.2,84,1,"happy","playful"],[17.8,74,1,"scared","nervous"],[25.6,74,1,"scared","shock"],[34,16,1,"scared","nervous"],[46.6,16,1,"scared","panic"],[47.4,16,1,"scared","panic",{hid:1}]],
 gra:[[6,170,-1,"neutral","smug"],[11.2,170,-1,"happy","troll"],[14,170,-1,"happy","proud"],[17.8,146,-1,"neutral","poker"],[25.6,146,-1,"scared","shock"],[34,26,1,"scared","nervous"],[47.9,26,1,"surprised","shock"],[49.8,26,1,"sad","sob"]],
 dot:[[0,232,-1,"neutral","poker",{hid:1}],[12.8,200,-1,"neutral","poker"],[15.8,168,-1,"neutral","stare"],[19.8,168,-1,"neutral","stare"],[25.6,160,-1,"scared","shock"],[34,66,1,"angry","stare"],[41.1,66,1,"surprised","shock"],[43,66,1,"angry","stare"],[48,66,1,"surprised","shock"],[49.5,66,1,"sad","gloom"]],
 bri:[[0,232,-1,"neutral","meh",{hid:1}],[13.2,215,-1,"neutral","meh"],[17.8,188,-1,"neutral","meh"],[18,188,-1,"scared","nervous"],[22,188,-1,"neutral","poker"],[27,180,-1,"angry","stare"],[34,88,1,"angry","stare"],[41.1,88,1,"surprised","shock"],[43,100,1,"angry","rage"],[44.8,94,1,"angry","stare"],[48,94,1,"surprised","shock"],[49.5,94,1,"sad","gloom"]],
 vil:[[0,176,-1,"angry","evil"],[5.8,232,-1,"angry","evil",{hid:1}],[25.1,232,-1,"angry","evil"],[26.4,205,-1,"angry","evil"],[28.4,176,-1,"angry","evil"],[34,150,-1,"angry","evil"],[46.7,145,-1,"angry","evil"],[47.5,145,-1,"angry","evil",{hid:1}]],
 gua:[[6,26,1,"neutral","poker"],[25.6,26,1,"scared","panic"],[26.6,8,1,"scared","panic"],[31,8,1,"scared","panic",{hid:1}],[0,26,1,"sad","gloom",{hid:1}]],
 che:[[6,46,1,"happy",null],[25.6,46,1,"scared","shock"],[26.8,8,1,"scared","panic"],[31,8,1,"scared","panic",{hid:1}],[0,46,1,"sad","gloom",{hid:1}]],
 tou:[[6,214,-1,"excited","sparkle"],[25.6,214,-1,"surprised","shock"],[29.4,214,-1,"surprised","shock"],[30.2,232,-1,"scared","panic"],[31.6,232,-1,"scared","panic",{hid:1}],[0,214,-1,"sad","gloom",{hid:1}]]
 },
 FOC:[[0,"ins","vil"],[6,"ins","min"],[8.7,"ins","pip"],[11.4,"gra","ins"],[14,"min","gra"],[15.8,"dot","ins"],[18,"bri","dot"],[19.8,"dot","ins"],[22.4,"ins","dot"],[25,"vil","ins"],[28.8,"ins","vil"],[29.4,"tou","ins"],[31.6,"ins","vil"],[34,"ins","vil"],[41,"ins","vil"],[43,"bri","vil"],[44.8,"ins","vil"],[47.8,"min","ins"],[49.8,"ins","gra"]],
 LINES:[
 [3,5,"ins","I told him to walk.","sad"],
 [6.6,8.2,"pip","Race you to the clock shop!","excited"],
 [8.7,11.2,"ins","Walk, Pip. Disasters love people who run.","dry"],
 [11.4,13.8,"gra","Disasters love everyone, boy. Rules just make them wait.","happy"],
 [14,15.6,"min","Ha ha ha!","happy"],
 [15.9,18,"dot","Inspector. The bell tower is ticking backwards.","serious"],
 [18.2,19.6,"bri","Backwards... to what?","scared"],
 [19.9,22,"dot","Not a clock. A countdown.","serious"],
 [22.6,24.6,"ins","Then we stop it. Together.","determined"],
 [25.8,27.6,"vil","Time is up, Inspector.","menace"],
 [27.9,28.9,"ins","Not today.","angry"],
 [29.4,31,"tou","Is this part of the tour?!","scared"],
 [41.3,42.7,"vil","Tick... tock.","menace"],
 [43,44.6,"bri","Back off! Back off! Back off!","angry"],
 [44.9,46.1,"ins","Not on my watch!","rage"],
 [46.8,47.6,"vil","See you at midnight.","menace"],
 [48.2,49.4,"mina","PIP?!","cry"],
 [50,51.6,"gra","He's gone...","sad"],
 [52.6,55,"ins","I told him... to walk.","cry"]
 ],
 EV:[[1.8,"thunder"],[2.9,"thunder"],[17.3,"bell"],[22.4,"bell"],[22.6,"stinger"],[25.2,"menace"],[27.9,"draw"],[29.4,"scratch"],[32.8,"thunder"],
 [36.6,"whoosh"],[37.1,"clash",1],[37.9,"clash",1],[38.7,"clash",1],[39.5,"clash",2],[40.3,"clash",1],[41.0,"hit",3],[41.6,"thud"],
 [42.9,"block",2],[43.2,"flurry"],[44.6,"flurry_end"],[45.2,"whoosh"],[46.1,"boom",4],[47.5,"smoke"],[48.1,"gasp"],[52.0,"sting_sad"],[57,"tick"]]
};
function tkEntry(id,s){var a=TL.K[id],r=null;for(var i=0;i<a.length;i++)if(a[i][0]<=s&&(!r||a[i][0]>=r[0]))r=a[i];if(!r){r=a[0].slice();r[5]=Object.assign({},r[5]||{},{hid:1});}return r;}
SEQ.test={name:"test",d:58.6,
 shots:[{t:0,id:"medium"},{t:2.6,id:"cu"},{t:4.2,id:"pull"},
 {t:6,id:"wide",tr:"fade"},{t:8.6,id:"two",tr:"cut"},{t:11.3,id:"medium",tr:"cut"},{t:13.9,id:"wide",tr:"cut"},{t:15.8,id:"ots",tr:"cut"},{t:18,id:"mcu",tr:"cut"},{t:19.9,id:"dutch",tr:"cut"},{t:22.3,id:"push",tr:"cut"},
 {t:25,id:"xwide",tr:"cut"},{t:25.9,id:"low",tr:"cut"},{t:27.8,id:"medium",tr:"cut"},{t:29.3,id:"medium",tr:"cut"},{t:31.2,id:"wide",tr:"cut"},
 {t:34,id:"wide",tr:"cut"},{t:35.2,id:"cu",tr:"cut"},{t:36.2,id:"cu",who:1,tr:"cut"},{t:36.7,id:"whip",tr:"cut"},{t:37.1,id:"full",tr:"cut"},{t:38.7,id:"medium",tr:"cut"},{t:40.1,id:"track",tr:"cut"},{t:41,id:"slow",tr:"cut"},{t:42.9,id:"wide",tr:"cut"},{t:43.1,id:"medium",tr:"cut"},{t:44.7,id:"push",tr:"cut"},{t:46,id:"wide",tr:"cut"},{t:47.1,id:"wide",tr:"cut"},
 {t:48,id:"mcu",tr:"cut"},{t:49.6,id:"full",tr:"cut"},{t:51.8,id:"medium",tr:"cut"},{t:55,id:"pull",tr:"fade"}],
 setup:function(){loc="street";night=true;setBG();mode="seq";duoSc=null;TL.sc=-1;TL.done={};TL.lastS=-1;
  ents=TL.chars.map(function(id){var k=TL.K[id][0];var e=mkE(id,k[1],k[2]);e.px0=k[1];return e;});
  armSet("ins","sword",true);armSet("vil","blade",true);},
 act:function(s,E){
  var sc=s<6?0:s<17.5?1:s<25?2:s<34?3:s<50?4:5;
  if(sc!==TL.sc){TL.sc=sc;
   FXS.rain=FXS.storm=FXS.snow=FXS.fog=FXS.leaves=FXS.flies=FXS.fire=FXS.smoke=FXS.birds=FXS.rays=0;
   if(sc===0){night=true;setBG();FXS.rain=1;FXS.storm=1;FXS.fog=1;}
   if(sc===1){night=false;setBG();FXS.rays=1;FXS.birds=1;FXS.leaves=1;armSet("ins","sword",false);armSet("vil","blade",false);}
   if(sc===2){night=true;setBG();FXS.fog=1;FXS.rain=1;}
   if(sc===3){FXS.fog=1;FXS.rain=1;FXS.storm=1;}
   if(sc===4){FXS.fog=1;FXS.rain=1;FXS.storm=1;}
   if(sc===5){FXS.rain=1;FXS.fog=1;}
  }
  if(s>=27.9&&!ARM.vilOn){ARM.vilOn=1;armSet("ins","sword",true);}
  if(s>=26.8&&!ARM.bOn){ARM.bOn=1;armSet("bri","shield",true);armSet("vil","blade",true);}
  if(s>=47.5&&ARM.vilOn!==2){ARM.vilOn=2;armSet("vil","blade",false);}
  var talkMap={};TL.LINES.forEach(function(l){if(s>=l[0]&&s<=l[1])talkMap[l[2]==="mina"?"min":l[2]]=l;});
  // events
  TL.EV.forEach(function(ev,i){if(s>=ev[0]&&!TL.done[i]&&TL.lastS<ev[0]+1){TL.done[i]=1;var k=ev[1],P=function(id){return ents.filter(function(q){return q.id===id;})[0];};
   TEST_LOG.push({s:ev[0],k:k});
   if(k==="thunder"){flash=.14;shake=.25;}
   if(k==="clash"){flash=.07;shake=.45;var q=P("ins");emote(q,"spark",.6);}
   if(k==="hit"){flash=.12;shake=1;emote(P("ins"),"star",.8);}
   if(k==="block"){flash=.06;shake=.6;emote(P("bri"),"spark",.6);}
   if(k==="flurry"){shake=1.1;}
   if(k==="boom"){flash=.22;shake=1.6;}
   if(k==="bell"){shake=.3;}
   if(k==="smoke"){FXS.smoke=1;}
   if(k==="scratch"){emote(P("tou"),"vein",1);}
  }});
  TL.lastS=s;
  var out={};
  TL.chars.forEach(function(id){var q=ents.filter(function(x){return x.id===id;})[0],ke=tkEntry(id,s),ex=ke[5]||{};var I={x:ke[1],dir:ke[2],kp:7};q.mood=ke[3];q.face=ke[4];q.hidden=!!ex.hid;
   if(ex.sy){I.sy=ex.sy;}if(ex.ln!=null)I.ln=ex.ln;if(ex.hop)I.hop=Math.abs(Math.sin(s*11+q.ph))*1.4;
   if(talkMap[id]){I.talk=1;if(id!=="ins"&&id!=="vil")I.hN=[9+Math.sin(s*3)*3,-30+Math.sin(s*4)*4];}
   if(sc===1&&s>8&&s<9)I.hop=Math.abs(Math.sin(s*9))*1.2;
   if(id==="tou"&&sc===1)I.hN=[8,-36];
   out[id]=I;});
  // sword poses
  var A=out.ins,V=out.vil;
  if(s>=27.9&&s<34){A.hN=[16,-26];V.hN=[14,-24];}
  if(s>=34&&s<36.6){A.hN=[15,-26+Math.sin(s*5)*2];V.hN=[14,-24];A.x=118;}
  function swing(t0,d){var k=(s-t0)/d;return k>=0&&k<=1?Math.sin(Math.PI*k):0;}
  if(s>=36.6&&s<41){var pk=0,q=[[36.6,.5,1],[37.8,.6,-1],[38.6,.6,1],[39.4,.6,-1],[40.2,.6,1]];
   q.forEach(function(r){var k=swing(r[0],r[1]);if(k>0){if(r[2]>0){A.x=118+k*24;V.x=150-k*8;A.hN=[22,-14+(1-k)*-18];V.hN=[10,-30];}else{V.x=150-k*28;A.x=118-k*6;V.hN=[22,-14+(1-k)*-18];A.hN=[10,-30];}}});
   if(A.hN==null){A.hN=[14,-28];V.hN=[14,-26];}}
  if(s>=41&&s<43){A.x=90;A.ln=-.35;A.hN=[8,-12];V.x=118;V.hN=[24,-16];}
  if(s>=43&&s<44.7){var b=out.bri;b.x=104+Math.sin(s*22)*4;b.hN=[18,-20+Math.sin(s*22)*8];b.talk=1;}
  if(s>=44.8&&s<46.1){A.x=112+16*eo(Math.min(1,(s-44.8)/1.3));A.hN=[24,-30+(s-44.8)*16];}
  if(s>=46.1&&s<47.6){A.hN=[26,-12];V.x=145+Math.min(1,(s-46.1)/.5)*40;V.ln=-.5;V.hN=[10,-26];}
  if(s>=46.4&&s<47.4){out.pip.x=140;}
  if(s>=46.6&&s<47.5){out.pip.x=V.x-8;}
  if(s>=51.8){A.sy=.8;A.ln=.45;A.hN=[10,-10];}
  // order ents by focus
  var f=TL.FOC[0];TL.FOC.forEach(function(r){if(s>=r[0])f=r;});
  var order=[f[1],f[2]];TL.chars.forEach(function(id){if(order.indexOf(id)<0)order.push(id);});
  E.sort(function(a,b){return order.indexOf(a.id)-order.indexOf(b.id);});
  return E.map(function(e){return out[e.id];});}};
