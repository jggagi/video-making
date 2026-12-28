const jump=()=>A(7.27,7.44)-A(7.47,7.82)+.51*(A(8.28,8.39)-A(8.41,8.7));
const ache=()=>.38*(A(7.2,7.57)-A(8.5,9.4))+.26*A(17,18)+.69*A(23.11,24.3)-.2*A(32.91,34.1);
const rgb=(clr,a)=>clr+Math.max(0,Math.min(255,Math.round(a*255))).toString(16).padStart(2,'0');
const gold='#ffe6a4',ice='#9aeeff';
function glow(x,y,r,col,alpha=1){
 box(x-r,y-r,2*r,2*r,halo(x,y,r,rgb(col,alpha),col+'00'))
}
function spark(x,y,r,col){
 glow(x,y,r*7,col,.42);E(x,y,r,r,col);E(x,y,11*r,.246*r,rgb(col,.46))
}
function specks(count=128,g=.62){
 for(let j=0;j<count;j++){
 let s=frand(j+3),x=(frand(j+81)*W+19*now*(1+s))%W,y=(frand(j+543)*H+H*3-now*22*(1+s))%H;
 E(x,y,1.8*s+.1,1.9*s+.1,rgb(j%4?ice:gold,s*g))
 }}
function aperture(r){
 c.beginPath();c.arc(0,0,r,0,T);c.clip()
}
function dial(r,dir,lw=1){
 save();c.rotate(dir);
 E(0,0,r,r,null,'#fff0ba95',lw);
 for(let i=0;i<108;i++){
 let b=i*T/108,x=cos(b),y=sin(b),d=(i%9?4:14);
 c.strokeStyle=i%9?'#e3e2c28a':gold;c.lineWidth=i%9?1.2:2.8;
 c.beginPath();c.moveTo(x*r,y*r);c.lineTo(x*(r+d),y*(r+d));c.stroke()
 }back()
}
function observatory(){
 box(0,0,W,H,G(0,0,0,H,'#030c18','#0c2436','#060e1b'));
 glow(700,406,737,'#217195',.27);
 for(let i=0;i<28;i++){
 let x=i*62-50;box(x,0,2,H,'#1b344366');box(x+5,0,6,H,'#050a1238');
 for(let j=0;j<5;j++){box(x+10,80+176*j,23,4,'#609eae44');box(x,96+176*j,56,1,'#86cfe52c')}
 }
 for(let i=0;i<18;i++){
 let x=i*104-72;P('M'+x+' 0l-35 124v31l23 27v94l-22 32v370l21 28v169h-18V720l-23 -28V304l20 -31v-89l-24 -24V127L'+(x-14)+' 0','#081221','#3d617959',1)
 }
}
function jewel(x,y,r,i,brightness=1){
 let warm=i%5==0,col=warm?'#ffbe76':i%3?'#7cddfa':'#b4b0fe';
 if(x<-1.6*r||x>W+r*1.6||y<-1.6*r||y>H+r*1.6)return;
 save();tr(x,y,0,r/80);c.globalAlpha*=brightness;
 glow(0,0,127,col,.16);E(0,0,87,87,'#050f19','#527789',2);
 E(0,0,79,79,G(0,-80,0,80,'#081327',rgb(col,.45),'#0b1b28'),col,1.5);
 save();aperture(77);
 E(-16+29*sin(i),-15,31,31,rgb(col,.69));E(-10+29*sin(i),-21,32,31,'#1c3041');
 for(let j=0;j<18;j++){
 let h=frand(i*18+j)*47+7,xx=j*10-90;
 box(xx,47-h,11,122,'#0c1f31');box(xx+2,49-h,5,1.8,j%3?gold:ice);
 box(xx+2,59-h,2,6,'#7ad1ee77')}
 E(0,4,78,60,null,rgb(col,.7),1,-.3);back()
 E(0,0,101,23,null,rgb(gold,.82),1.5,.37*sin(i+now*.3));
 spark(-30,-48,4,col);back()
}
function chamber(){
 observatory();
 let q=A(12.3,16.16),m=A(13.4,17.8);
 let x=tall?433:800-272*m,y=tall?580-95*q:449-16*q,r=1/(1/1150+q*(1/252-1/1150));
 for(let j=-3;j<=3;j++)for(let i=-4;i<=4;i++){
 if(!j&&!i)continue;
 jewel(x+i*2.68*r,y+j*2.66*r,r*.63,j*9+i+50,.24)}
 save();tr(x,y,0,r/255);
 glow(0,0,450,'#599bec',.31);
 for(let i=0;i<4;i++){
 save();c.rotate(.75+i*PI*.5);
 box(-47,276,94,550,'#172736');box(-33,280,62,550,'#0c1420');box(-10,285,3,500,'#90cfdd99');
 for(let j=0;j<4;j++)box(-29,301+j*11,59,4,'#776d58');back()}
 E(0,0,302,302,G(0,-305,0,300,'#e6b67d','#725638','#162631','#b28754','#243440'),'#050810',4);
 E(0,0,296,296,'#0b1723','#b8c7c5',1.2);dial(274,now*.085);
 E(0,0,268,268,'#223447','#938568',4);
 E(0,0,259,259,'#020912',ice,1.8);
 save();aperture(255);
 img(town,5,5,town.width-10,town.height-10,-255,-255,510,510,.51,.43,1.04);
 for(let i=0;i<97;i++){
 let s=frand(i+36),tt=Math.min(now,14.18);E((frand(i)*510+tt*8)%510-255,(frand(i+100)*510+tt*(14+s*29))%510-255,.3+s*.95,.4+s*1.16,'#f4f3d7de')
 }
 box(-256,-256,512,512,halo(0,0,257,'#040f1700','#0521368a'));
 let b=A(13.7,14.65)*630-311;
 box(-260,b,520,2,'#c0fbff');box(-260,b-65,520,65,G(0,b-66,0,b,'#83ebff00','#86efff7c'));
 save();c.globalAlpha=A(14.18,14.7);box(-150,73,300,69,'#081723db');label('06 : 14 : 24',0,109,39,ice,'hei');flake(140,-59,.87,.62);back();
 L('M-226 -33 Q-195 -211 3 -238','#eaffff91',4.5);L('M-226 77 Q-176 213 22 242','#91c7ee9d',2);back();
 for(let j=0;j<12;j++){
 save();c.rotate(T*j/12+.26);E(0,288,4.2,4.2,'#0d1721','#9f8568',.9);back()}
 E(0,0,373,107,null,'#ffdd8682',1.7,-.38+.15*sin(now*.52));
 spark(254,6,5.3,ice);spark(-252,26,4,gold);back();
 save();if(tall){tr(427,994,0,1.09);tr(-1200,-430)}c.globalAlpha=A(14.06,14.68);
 box(920,220,632,440,G(920,0,1552,0,'#04101ccd','#07121ad6','#090f1800'));
 label('第  0041  号模拟试航',965,283,37,gold,'song','left');
 box(966,338,496,1.7,'#68b0c8');
 label('舱 内',965,426,32,'#a1d2dc','hei','left');
 label('200 年',1458,419,76,'#fff6d9','song','right');
 label('地 球',965,554,32,'#a1d2dc','hei','left');
 label('90 天',1458,547,76,'#fff6d9','song','right');
 box(966,627,496,1.7,'#68b0c8');back();specks(85)
}
function hangar(){
 background(1,.52,1.08);box(0,0,W,H,G(0,0,0,H,'#031426e5','#08213cbb','#021322ad'));
 let off=now*11;
 for(let i=0;i<13;i++){
 let x=i*137-(off%137);box(x,0,.8,H,'#cef6ff12')}
 glow(432,184,618,'#71ceff',.19);specks(60,.36)
}
function hull(mirror=false){
 if(!mirror)hangar();let q=A(22.8,29.1),gone=A(28,29.27);
 save();tr(tall?448:798,(tall?722:425)+8*sin(now*1.86),(tall?-1.07:0)-.09+.09*q,(tall?.91:1)-.095*q);
 c.globalAlpha*=1-gone;
 let beta=.26+.34*q,spin=now*.49;
 function project(x,r,a){let z=sin(a)*r,y=cos(a)*r,depth=z*cos(beta)+x*sin(beta),s=1860/(1860+depth);return [(x*cos(beta)-z*sin(beta))*s,(y+.11*depth)*s]}
 function line(list,col,w){
  c.beginPath();list.forEach(([x,y],i)=>i?c.lineTo(x,y):c.moveTo(x,y));c.strokeStyle=col;c.lineWidth=w;c.stroke()
 }
 function ring(x,r,col,w=1){line(Array.from({length:61},(_,i)=>project(x,r,i*T/60)),col,w)}
 let v=[[-495,1],[-451,43],[-326,79],[-299,78],[-269,51],[-102,48],[-84,80],[118,80],[147,49],[411,49],[437,82],[470,82],[523,68],[588,92],[615,92]];
 glow(0,0,607,'#19aece',.19);
 for(let [x,r] of v)ring(x,r,ice,1.75);
 for(let i=0;i<18;i++)line(v.map(([x,r])=>project(x,r,spin+i*T/18)),i%3?'#88dae696':ice,i%3?1:1.7)
 for(let n of [-174,64,273]){
 let r=n==64?226:181;
 for(let j of [-24,-19,19,24]){ring(n+j,r,ice,1.7);ring(n+j,r-24,'#8fcae1b2')}
 for(let i=0;i<48;i++){
 let a=i*T/48+spin;
 line([project(n-24,r,a),project(n+24,r,a),project(n+24,r-24,a)],i%5?ice:gold,1.4);
 if(i%6==0){line([project(n-20,47,a-.11),project(n,r-24,a),project(n+20,47,a+.11)],gold,1.5);let [x,y]=project(n,r,a);spark(x,y,2,gold)}
 }}
 for(let i=0;i<35;i++)ring(412+i*5,73+12*cos(i*.18),'#7eeffd7a',1)
 for(let i=0;i<55;i++){
 let a=spin+i*.41,[x,y]=project(-438+i*6,56,a);box(x,y,6,3,gold)}
 let z=-751+1520*A(22.8,25.79);box(z,-301,2.4,620,'#cff7fcb3');glow(z,1,100,'#bcffff',.2);
 back()
 if(mirror)return;
 if(gone){save();c.globalAlpha=gone;background(1,.52,1.08);box(0,0,W,H,'#0323404f');back()}
 save();c.globalAlpha=A(23,23.66)*(1-A(28.3,29.3));
 label('中 选 设 计     /     0 0 4 1',W/2,tall?230:130,tall?39:31,gold,'hei');back();specks(135)
}
function worlds(){
 box(0,0,W,H,G(0,0,0,H,'#030b13','#132f48','#040a13'));glow(761,433,600,'#4b94bc',.42);
 let q=A(33.25,37.84);save();if(tall)tr(-368,325);
 for(let k=9;k>=0;k--){
 let d=1.46+k*1.04+q*1.3;
 let r=5160/d;
 save();tr(733+88*q,399,-.24+q*.24);c.scale(1,.57);
 E(0,0,r,r,null,'#7599a451',12/d);E(0,0,r*.92,r*.92,null,'#ffd7983b',6/d);back();
 for(let j=0;j<38;j++){
 let a=(j+k*.48)*T/38+.07*q+.011*now,r2=r*(.78+.015*sin(j)),x=r2*cos(a),y=r2*.57*sin(a),ang=-.24+q*.24;
 let X=733+88*q+x*cos(ang)-y*sin(ang),Y=399+x*sin(ang)+y*cos(ang);
 save();if(tall)tr(368,-325);let u=1-A(33.65+(j%6)*.074+k*.116,34.49+(j%6)*.074+k*.116);
 jewel(X+(tall?-368:0),Y+(tall?325:0),r*.054,k*39+j,.44+.45*u);back()
 }}
 glow(800,416,286,'#081421',.96);
 save();c.globalAlpha=A(33.64,34.2)*(1-A(35.67,36.03));
 box(0,251,1600,349,G(0,251,0,600,'#04111d00','#061522e5','#04111d00'));
 label('模 拟 世 界',800,331,33,ice,'hei');
 label('10,000',800,428,114,'#fff1d1','song');
 label('等 待 清 除 确 认',800,518,33,'#ffb37a','hei');
 back();back();specks(97)
}
function touch(){
 save();if(tall)tr(-439,342);
 // Point of view across the glass, wrist turns and index finger stops at the surface.
 let a=A(35.2,36.21),b=A(36.22,36.83),ret=A(36.67,36.92)-.46*A(36.92,37.55)+1.1*A(37.63,38.32);
 save();c.globalAlpha=A(35.5,36.16);
 let u=A(35.52,36.75);
 tr(973-85*u,348+19*u,.057-.08*u,.21+1.03*u);
 glow(0,0,231,'#fac77d',.46);E(0,0,149,149,'#091d26','#ffe6b0',2);dial(162,now*.174,1.1);
 save();aperture(143);
 photo(1,-143,-143,286,286,1.05,.5,.5);
 box(-144,-144,288,288,halo(0,0,148,'#ffc27715','#49200d9a'));
 E(-8,-3,119,132,null,'#fee7aa52',1.8,.71);
 back();spark(-117,-88,4,gold);back();
 save();tr(853+410*(1-a)+54*ret,490+520*(1-a)+141*ret,-.1-.43*(1-a)+.16*b+.13*ret,1.16);
 let skin=G(42,-80,272,334,'#ffdda6','#e6a476','#ab5745','#431f28');
 let contour='M173 446 L154 311 Q114 249 87 203 L-7 102 Q-24 84 -19 72 Q-15 55 7 59 L81 107 L17 -65 Q6 -104 25 -110 Q40 -116 51 -91 L124 61 L91 -77 Q87 -103 105 -105 Q124 -107 132 -82 L180 56 L165 -45 Q163 -65 181 -67 Q199 -68 204 -42 L229 79 L236 19 Q239 0 255 3 Q274 5 274 27 L277 149 Q286 203 274 251 L299 367Z';
 P(contour,skin,'#251b25',3.5);
 save();clip(contour);
 F('M-35 77 Q37 85 84 136 Q131 156 149 120 Q141 164 99 163 Q114 241 214 263 Q191 263 172 251 L204 352 L295 380 L276 480 L65 477Z','#b76b52');
 F('M205 -11 L237 131 L278 145 L297 255 L287 270 L251 222 L229 162 L224 118 L203 112Z','#af5c4b');
 L('M18 -77 L96 100 M-8 61 L66 105 M96 -80 L144 71 M176 -48 L198 73','#ffedbd',4);
 L('M55 -31 L72 -39 M111 -27 L133 -31 M186 6 L200 2 M91 88 L112 121 M138 53 Q168 78 171 119 M204 67 L211 105 M254 54 L266 56 M113 153 Q150 196 142 225 M187 199 Q190 150 166 115','#924938',2);
 for(let [x,y,z] of [[32,-87,-.36],[110,-80,-.23],[184,-44,-.18],[256,26,.045]]){
 save();tr(x,y,z);P('M-9 -6 Q-6 -20 6 -16 Q13 -12 10 6 Q-8 14 -9 -6','#f9bc92','#bf836a',1.4);back()}
 back();
 P('M119 333 L289 274 L443 521 L218 630Z','#852f27','#2d1d24',3);
 P('M119 333 L291 272 L307 319 L132 382Z','#c35639','#291e22',3);
 for(let j=0;j<23;j++)L('M'+(128+j*7)+' '+(335-2.49*j)+'l12 36','#923427',2.5);
 if(b){glow(30,-110,99,ice,.66*(1-b));E(30,-110,193*b,193*b,null,rgb(ice,1-b),2);E(30,-110,164*b,164*b,null,rgb(gold,.8*(1-b)),1.4)}
 back();back()
}
function chamberLights(){
 for(let i=0;i<5;i++){
 let x=i*291-85+20*sin(now*.41+i);
 box(x,0,2,H,'#c0ebff26');box(x+9,0,5,H,'#74d4ee0e')
 }
}
function mother(){
 hangar();
 for(let i=0;i<5;i++)jewel(117+i*170,382+66*sin(i+now*.35),59+26*cos(i),i,.58);
 let tt=5.75+1.25*A(6.57,7.19)+.85*A(7.2,8.13)+.25*A(8.15,9.5)+.08*sin(now*2.1);
 if(now<7.23)tt=5.75+1.2*A(6.64,7.64);
 else if(now<8.11)tt=6.58+1.3*A(7.18,8.13);
 let x=1030,y=452,z=2.31;
 if(now>=7.23&&now<8.97){x=1338;y=-676;z=2.44}
 else if(now>=8.97&&now<12.1){z=.977+.062*A(8.97,12.1);x=1039;y=237}
 else if(now>17&&now<23){
 let q=A(18.18,21.95);z=1.13+1.28*q;x=1123+33*q;y=254+157*q;
 }else if(now>24&&now<27){x=1237;y=471;z=3.61+.34*A(24.86,26.91)}
 else if(now>29&&now<34){
 let q=A(30.08,33.1);z=2.45+1.32*q;x=1159+72*q;y=420-51*q}
 else if(now>38){
 let q=A(38.12,43.67);x=1128+168*q;y=401-44*q;z=2.17+1.44*q
 }
 if(tall){
 if(now>=7.23&&now<8.97){x=1066;y=-244;z=2.15}
 else if(now>=8.97&&now<12.1){x=672;y=383;z=1.14+.05*A(9,12)}
 else if(now>17&&now<23){let q=A(18.18,21.95);x=614+63*q;y=405+275*q;z=1.25+1.35*q}
 else{x=653+58*A(30,33);y=672;z=Math.min(z,3.02)}
 }
 save();tr(x,y,0,z);sit(tt);back();
 box(0,0,W,H,G(0,0,1580,0,'#339ac11c','#134b7217','#0917336b'));
 save();c.globalCompositeOperation='screen';glow(349,314,613,ice,.13+.05*sin(now*1.6));
 if(now>29){
 for(let i=0;i<6;i++){let q=A(30.5,34.17);
 let x=(i*218+(now-31)*-13.7+1550)%1440, y=280+89*sin(i*.61);
 glow(x,y,10,ice,.146);}
 for(let i=0;i<6;i++){
 let x=56+i*314+83*cos(now*.56+i);let y=347+244*sin(now*.49+i*.42);
 E(x,y,115,117,null,'#5fdceb20',1.7);glow(x,y,133,ice,.046)
 }}
 back();chamberLights();specks(71,.41)
}
