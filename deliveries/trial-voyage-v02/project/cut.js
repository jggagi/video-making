function poster(){
 save();tr(0,0,0,scale);sky(1.03,.32);now=2;flecks(161,true);box(0,0,W,H,G(0,0,0,H,'#08183432','#0c132325','#0d151de0'));
 save();tr(tall?642:1180,tall?602:441,0,tall?1.44:2.02);sit(3.22);back();
 let x=tall?423:386,y=tall?213:365;
 box(0,0,W,H,G(0,0,tall?0:990,tall?540:0,'#081626a1','#071e3200'));
 label('试 航',x,y,tall?148:192,'#fff4d3','song','center',2);
 label('T R I A L    V O Y A G E',x,y+(tall?106:145),tall?27:32,'#ffdb9b','hei');
 shade(.66);label('两百年后，地球回信了',tall?450:x,tall?1060:716,tall?55:54,'#fff8db','song','center',2.2);back()
}
function flake(x,y,s,a) {
 save();tr(x,y,a,s);glow(0,0,51,'#cfeaff',.3);
 for(let i=0;i<6;i++){c.rotate(PI/3);L('M0 0V-21 M-6 -17L0 -11L6 -17 M-4 -9L0 -5L4 -9','#fff9e3',1.7)}
 back()
}
function frozen(){
 const hold=U(16.44,16.54,now)-U(18.4,18.52,now),clock=now-Math.max(0,Math.min(now-16.5,1.96));
 let x=tall?398:400,y=tall?678:406;
 background(0,.31,1.32);box(0,0,W,H,'#0719328d');
 let saveNow=now;now=clock;flecks(245,true,W,H);now=saveNow;
 save();tr(x,y,0,tall?.89:1.06);
 let r=204;
 E(0,0,r+13,r+13,'#0b2a39ae','#DBC08B',3);
 dial(r,.0,1.3);dial(179,clock*.023,.85);
 let phi=clock*PI/2;
 E(179*cos(phi),179*sin(phi),7,7,ice);glow(179*cos(phi),179*sin(phi),47,ice,.7);
 label('档 案 室    /    4 1',0,-71,24,gold,'hei');
 label('06 : 14 : '+Math.floor(23+clock-15),0,6,45,'#f5f9ea','hei');
 L('M-99 54H99','#bbddde',1.4);for(let j=0;j<13;j++)box(-88+j*14,80,7,9+7*sin(clock*8+j),ice);
 flake(-35-(clock-16.5)*56,-280+(clock-16.5)*69,1.22,clock*.42);
 flake(243-(clock-16.5)*40,-54+(clock-16.5)*108,.78,clock*.73);
 back();
 if(!tall){save();tr(1310,437,0,2.13);sit(1,false);back()}
 let q=A(16.45,17.42)-.24*A(17.5,17.81)+.22*A(17.81,18.17)-.57*A(18.46,18.96);
 save();tr(x+(tall?208:258)+230*(1-q),y-(tall?46:58)+498*(1-q),-.52+.17*q,tall?1.28:1.17);
 P('M65 437L44 257 Q-6 176 -30 102 Q-35 83 -22 82 Q-8 79 23 126 L-9 21 Q-18 -13 1 -10 Q12 -11 17 10 L54 94 L62 52 Q71 31 86 50 L96 81 Q110 64 121 82 L139 115 Q158 101 168 131 L177 199 Q179 239 158 279 L224 473Z',G(0,-17,170,263,'#ffe3b8','#d8966d','#884638'),ink,3);
 L('M55 93L70 142 M96 81L108 139 M139 115L144 155 M7 52L27 45 M26 126Q46 141 60 173','#904e3a',2.2);
 P('M-5 2 Q-1 -9 6 -2 L12 14 L1 18Z','#ffe6be','#cc8968',1.3);
 P('M28 246L178 218L322 683H112Z',G(60,256,252,473,'#437077','#1e3e47','#0a2234'),ink,3);
 for(let i=0;i<14;i++)L('M'+(37+i*10)+' '+(253-i*1.92)+'l13 47','#0d3442',3);back();
 if(hold>0)glow(x+(tall?217:258),y-56,65,'#a2ebff',hold*.38);
}
function outgoing(){
 let q=A(78.3,79.8);
 save();c.globalAlpha=A(76.86,77.21)*(1-A(80.08,80.41));
 tr(tall?397:313,tall?1008:610,0,tall?.94:.91);
 box(-266,-76,532,149,'#041623d9');box(-266,-76,3,149,gold);
 label('回 复 地 球    /    录 音',-232,-37,24,gold,'hei','left');
 for(let j=0;j<79;j++){
 let h=2+28*frand(60+j)*(.55+.45*cos(now*5+j*.041));
 box(-230+5.8*j,22-h,3,h*2,(j/79<=q)?gold:ice)}
 box(-231+q*460,-9,2,63,'#fff6d9');back()
}
function dispatch(){
 if(!cut(4.92)){sky(1.02,.26);flecks(303,true);stampTitle()}
 else if(!cut(7.4))letter();
 else if(!cut(11.56)){
 background(0,tall?.41:.62,1.04);box(0,0,W,H,'#15253a39');flecks(132,true,tall?246:600,H*.72);
 save();tr(tall?572:1060,tall?641:409,0,(tall?1.96:1.79)+.21*A(8,11.5));sit(2,false);back();
 let q=A(7.86,9.36);save();tr(tall?189:405,(tall?986:678)+174*q,-.19+.11*q,tall?.64:.84);paper(682,417);label("人口登记处    周青 收",0,-142,39,"#5c4538");for(let j=0;j<4;j++)box(-259,-69+j*47,495,2,"#8b634966");back()
 }
 else if(!cut(15.34))registry();
 else if(!cut(18.91))frozen();
 else if(!cut(23.28)){let v=now;now=17.32+(v-18.91)*1.09;world();now=v}
 else if(!cut(28.11))parts();
 else if(!cut(37.35))roster();
 else if(!cut(44.18))bands();
 else if(!cut(48.19))moments(1);
 else if(!cut(52.17)){photo(1,0,0,W,H,1.04,tall?.54:.55,.516);flecks(39)}
 else if(!cut(60.03))ledger();
 else if(!cut(62.2)){tape();save();tr(W*.48,H*.28,-.04);box(-257,-38,514,76,'#201b1dec');label('采访结束后   ·   00:43',0,0,37,gold,'hei');back()}
 else if(!cut(69.53))breathe();
 else moments(3)
}
function drawFilm(){
 const time=frame/24;now=time;t=now;save();tr(0,0,0,scale);c.lineJoin='round';c.lineCap='round';box(0,0,W,H,'#091420');
 if(frame<1776){dispatch();shade(.31)}
 else {
 now=time-74;t=now;
 if(now<2.42){
 save();if(!tall){tr(800,465,.015,1.28-.13*A(0,2.42));tr(-800,-450)}tape();back();glow(W*.88,96,735,'#ffad65',.25)
 }else if(now<6.43){
 background(0,.4,1.32);box(0,0,W,H,'#0d233e5f');flecks(211,true,tall?271:580,tall?1048:658);
 save();tr(tall?582:1022,tall?583:418,0,(tall?1.82:2.2)+.22*A(2.4,6.45));sit(.36+(now-2.42)*1.295);back();glow(338,558,718,'#fee1a6',.16);
 now=time;outgoing();now=time-74;
 }else if(now<12.04)mother();
 else if(now<18.37)chamber();
 else if(now<22.8)mother();
 else if(now<24.87)hull();
 else if(now<26.89){mother();save();c.globalCompositeOperation='screen';c.globalAlpha=.56*(1-A(26.35,26.89));
 if(!tall)tr(-348,-34,.07,1.11);let m=now;now=24.7+(m-24.87)*.57;hull(true);now=m;back()}
 else if(now<30.37)hull();
 else if(now<33.38)mother();
 else if(now<38.18){worlds();if(now>35.12)touch()}
 else mother()
 }
 now=time;
 box(0,0,W,H,halo(W/2,H*.46,987,'#070e1700','#01091465'));
 let sub=sequence.subtitles.find(([a,b])=>a<=frame&&frame<b);
 if(sub&&!(time>4.9&&time<7.4)){
 let y=tall?1202:777;
 box(0,y-145,W,310,G(0,y-145,0,y+165,'#09131e00','#060f1e91','#060f1e00'));
 label(sub[2],tall?421:800,y,tall?43:46,'#fffaea','hei','center',4.2)}
 let alpha=1-A(0,.28)+A(118.12,119.51);
 if(alpha>0)box(0,0,W,H,rgb('#040811',alpha));
 if(!tall){box(0,0,W,53,'#040811');box(0,847,W,53,'#040811')}
 back()
}
