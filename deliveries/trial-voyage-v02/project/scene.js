const A=(a,b)=>U(a,b,now),mix=(x,y,p)=>x*(1-p)+y*p;
function label(s,x,y,size,color='#fff2d2',font='song',align='center',stroke=0){
 save();c.textAlign=align;c.font=size+'px '+font;c.textBaseline='middle';c.fillStyle=color;
 if(stroke){c.strokeStyle='#120e15bc';c.lineWidth=stroke;c.strokeText(s,x,y)}
 c.fillText(s,x,y);back()
}
function img(im,u,v,w,h,x,y,iw,ih,fx=.5,fy=.5,z=1){
 let r=Math.min(w/(iw*z),h/(ih*z)),m=iw*r,n=ih*r;
 c.drawImage(im,u+(w-m)*fx,v+(h-n)*fy,m,n,x,y,iw,ih)
}
function background(b=0,fx=.5,z=1){let h=sets.height/2;img(sets,3,h*b+5,sets.width-6,h-10,0,0,W,H,fx,.48,z)}
function sky(z=1,fy=.27){img(town,19,20,town.width-38,town.height-40,0,0,W,H,.53,fy,z)}
function photo(i,x,y,w,h,z=1,fx=.5,fy=.5){
 let s=memory.width/2;img(memory,s*(i%2)+4,s*Math.floor(i/2)+4,s-8,s-8,x,y,w,h,fx,fy,z)
}
function shade(str=.42){
 box(0,0,W,H,G(0,H*.55,0,H,'#17131d00','rgba(12,16,25,'+str+')'));
}
function flecks(n,snow=false,xx=W,yy=H){
 for(let i=0;i<n;i++){
 let j=i+1,a=frand(j+231),r=frand(j+751),speed=snow?42+94*r:4+r*7;
 let x=((a*xx+6*xx)-(snow?31:3)*now+sin(now*.9+j)*10)%xx,y=(frand(j+680)*yy+now*speed)%yy;
 E(x,y,snow?1+3*r:1.6,snow?1+5*r:1.7,snow?'#f0f6ffc3':'#ffe4afa6')
 }}
function space(){
 box(0,0,W,H,G(0,0,W,H,'#0a1327','#1b3453','#0d182f'));
 for(let j=0;j<560;j++){
 let x=frand(j+3)*W,y=frand(555-j)*H,r=.7+1.45*frand(j+51);
 E(x,y,r,r,j%4?'#9caec7':'#fff8d9');
 if(j%32==0)E(x,y,6*r,6*r,halo(x,y,6*r,'#bddbff92','#a8daff00'))
 }
}
function world(){
 space();let r=tall?486:704,x=tall?775:1235,y=tall?1190:965;
 E(x,y,r+12,r+12,'#8ab9dc24');
 E(x,y,r,r,G(x-r,y-r,x+r*.36,y,'#f7dc96','#538ab6','#254561','#081426'));
 save();c.beginPath();c.arc(x,y,r-2,0,T);c.clip();tr(x,y,-.4);
 E(30,33,r+18,r+13,G(0,-r,0,0,'#42679d','#0e233e','#091327'));
 for(let j=0;j<86;j++){let z=frand(837+j)*r*1.6-r;let bx=(frand(j+4)-.5)*r*2+now*5-82;E(bx,z,55+frand(86+j)*r*.26,2+6*frand(j+2),'#afc9d91c',null,0,.15)}
 back();
 let ax=.165*W,ay=H*.246;
 E(ax,ay,85,85,halo(ax,ay,85,'#fbe6a56b','#fff9be00'));E(ax,ay,8,8,'#fff6cc');
 L('M'+(ax-34)+' '+ay+'h68M'+ax+' '+(ay-34)+'v68','#f9ebbf',1.8);
 let m=.82-.77*A(17.3,21.81),xx=mix(ax,x-r*.5,m),yy=mix(ay,y-r*.88,m);
 L('M'+xx+' '+yy+' L'+(x-r*.5)+' '+(y-r*.88),'#cfbe976c',1.35);
 E(xx,yy,34,34,halo(xx,yy,34,'#ffeb98ee','#f9da8300'));E(xx,yy,4,4,'#fffddd');
}
function framePhoto(i,deg,x,y,size,z=1.02){
 save();tr(x,y,deg);let h=size*.875;
 box(-size/2-14,-h/2-12,size+35,h+64,'#140b0a66');box(-size/2-17,-h/2-18,size+34,h+61,'#f4e5c4');
 photo(i,-size/2,-h/2,size,h,z,.47,.41);back()
}
function desk(){
 box(0,0,W,H,G(0,0,W,H,'#332225','#864f32','#423030'));
 for(let i=0;i<450;i++){let j=i+1;box(frand(i+2)*W,frand(j)*H,frand(j+41)*W*.4,.7+frand(i)*1.2,i%4?'#28151224':'#fee4c622')}
 box(0,0,W,H,halo(W*.35,H*.3,W*.68,'#ffc96b59','#fbbc5600'))
}
function paper(w,h,tone='#eddfbc'){
 box(-w/2+12,-h/2+19,w,h,'#1b16154f');box(-w/2+4,-h/2+6,w,h,'#c09c78');box(-w/2,-h/2,w,h,tone);
 box(-w/2,-h/2,w,h,G(-w/2,-h/2,w/2,h/2,'#ffdd7c18','#fffced23','#86513f2e'));
 for(let j=0;j<240;j++)E((frand(j+13)-.5)*w,(frand(j+19)-.5)*h,.6+1.5*frand(j),.75,'#79361626')
}
function letter(){
 desk();save();let q=A(4.92,5.32);
 tr(W*.49,H*(.46-.62*(1-q)),-.045,tall?.78:1.06);
 paper(902,498);
 for(let j=0;j<3;j++)box(-400,-92+j*108,794,1.5,'#65614b44')
 label('地 球   /   来 函',-391,-164,28,'#6b5540','hei','left');
 label('王荔后来过得好吗？',0,-2,68,'#383333');
 save();c.globalAlpha=A(6.64,6.79);E(325,136,70,70,null,'#9a3a2dc0',3);E(325,136,62,62,null,'#9a3a2db2',1.5);label('收 讫',325,139,36,'#984439');back();
 L('M-393 109 H90','#a69270',2);
 back()
}
function registry(){
 desk();save();tr(W*.48,H*.45,-.032,tall?.85:1.18);
 paper(862,650);
 label('第四十一号殖民地   /   人口登记处',0,-224,34,'#635041');label('收发登记',0,-160,47,'#2c3f47');
 for(let j=0;j<4;j++)box(-370,-83+94*j,740,1.6,'#86755b8a');
 for(let j=0;j<2;j++){label(j?'收到回函':'寄出名册',-341,-37+j*94,39,'#413626','song','left');label(j?'今晨   06  :  14':'昨夜   21  :  14',325,-37+j*94,39,'#294659','hei','right')}
 save();c.globalAlpha=A(14.0,14.5);label('相 隔   9   小 时',0,215,42,'#a43926');L('M-163 249 Q13 240 161 252','#a43926',2.7);back();back()
}
function roster(){
 desk();
 save();tr(W*(tall?.46:.56),H*.5,-.048,tall?.86:1.1);
 let jump=1-A(28.13,31.55);tr(0,-jump*2240);
 paper(842,tall?6940:5530);box(-421,-2765,842,2458,'#d8c69f');box(-421,-345,842,7,'#a04636');
 label('试航期间出生人员名册',0,-224,48,'#3c3027');
 label('共  2,370,000  人',0,-155,32,'#9d4c3b','hei');
 for(let j=0;j<48;j++){let y=-74+j*75;if(y-jump*2240>1070||y-jump*2240< -1080)continue;
 box(-371,y-39,743,1.5,'#9482638a');box(-224,y-39,1.5,75,'#93867690');
 label(String(j+1).padStart(4,'0'),-305,y,30,'#605549','hei');
 if(j===0){label('王  荔',-108,y,46,'#282424');label('附　更正申请',193,y,30,'#a34637')}
 else {let surname='周钱孙李陈刘吴林董何程叶苏潘常王赵宋罗江钟于胡曹舒丁秦方陆黎温徐',given='晨露帆宁宇清遥冬星微凡海荷远秋枫莹飞雨清杨晓东莎安阳月禾锦菁';let v=surname[j%surname.length]+'  '+given[(j*7)%given.length];label(v,-108,y,38,'#564e43');label('试航  '+(2+Math.floor(j*.19))+' 年  '+(1+j*5%12)+' 月',178,y,31,'#655745')}
 }
 let q=A(34.68,35.45);tr(325-289*q,-1490+q*1640,.14);if(q>0){paper(539,318,'#d4b68f');L('M-269 -159 L0 37 L269 -159','#9c795d',3);E(0,36,30,30,'#ad4831');label('王秀',-134,83,40,'#3c2d20')}back()
}
function band(y,angle,size){
 save();tr(-42,y,angle,size);box(-326,-29,700,78,'#613b2446');box(-338,-44,672,78,'#ece6cd');box(-338,-44,672,8,'#71a69f');box(-338,26,672,7,'#63918d');
 for(let j=0;j<6;j++)E(-302+j*32,-5,6,6,'#bf9c6c','#987c5e',1);
 label('0 4 1   ·   0 0 0 1',48,-2,31,'#394953','hei');
 for(let j=0;j<16;j++)box(208+j*6,-24,1+frand(j)*4,41,'#6e7167');
 P('M280 -40 Q348 -100 359 -21 L351 41 L287 30Z','#f9efd2','#c9b597');back()
}
function bands(){
 desk();save();let close=A(40.44,44.94);
 tr(W*.48,H*.458-close*54,-.066,(tall?.81:1.09)+.11*close);
 paper(860,780);label('母 婴 身 份 核 对',0,-275,40,'#514936');
 for(let j=0;j<5;j++)box(-339,-196+j*110,690,1.2,'#8d745074')
 band(-122,.03,1);band(17,-.065,.63);
 label('核对人',-206,200,37,'#615240');label('王  秀',53,201,65,'#3c3635');
 box(-19,218,8,10,'#efdfbc');E(47,202,146,64,null,'rgba(162,60,40,'+A(41.5,42.6)+')',3,.013);back()
}
function parts(){
 desk();let q=A(24.67,25.42);
 save();tr(tall?421:570,tall?600:390,-.06,tall?.78:1);
 paper(810,606,'#24465c');
 for(let j=0;j<26;j++){box(-404,-302+j*24,808,1,'#ddf7ff22');box(-385+30*j,-302,1,604,'#ddf7ff22')}
 label('发动机改装图',-356,-223,43,'#e5d6b5','song','left');
 for(let j=-1;j<2;j+=2){save();tr(0,0,0,1,j);L('M-292 98 L-184 61 L-160 76 H42 L128 36 H162 Q266 121 316 135 V0 M-284 98 V0 M-213 73 V0 M42 76 V0 M122 36 V0 M-188 43 H40 L158 12 L308 90','#deefdf',2)
 for(let a=0;a<9;a++){L('M'+(-126+17*a)+' 74l28 -32','#c0d5cd',2)}back()}
 L('M-333 0 H331 M-311 167H315 M-311 182V152 M315 182V152','#d6eddf',1.5);back();
 save();tr(tall?526:1120,H*.55-(1-q)*1390,.068,tall?.86:1);paper(506,629,'#8c4434');
 label('建城手册',0,-198,57,'#ffdf9c');photo(0,-209,-106,418,323,1,.5,.54);back();
 let u=A(26.06,26.66);
 save();tr(W*.47,H*.48+(1-u)*1140,.013,tall?.81:1);paper(712,426);label('附件三',0,-87,42,'#9b583c');label('出生人员名册',0,23,69,'#403c35');back()
}
function ledger(){
 desk();save();tr(W*.49,H*.46,.026,tall?.84:1.16);paper(835,620);
 label('王 荔',-231,-198,58,'#352d29');label('居民档案',225,-194,35,'#6f624a');
 for(let j=0;j<4;j++)box(-342,-123+j*89,689,1.7,'#71644f73');
 for(let j=0;j<3;j++){label(['结婚','退休','备注'][j],-238,-75+j*89,38,'#34352d');if(j<2){save();c.globalAlpha=A(52.91+j*2,53.1+j*2);tr(146,-77+j*89,-.055);label('已登记',0,0,37,'#9b422e');c.strokeStyle='#993d2f';c.lineWidth=2;c.strokeRect(-89,-30,178,59);back()}}
 save();c.globalAlpha=A(58.1,58.73);label('王荔一生……',-121,218,44,'#4a4840');L('M-251 224l'+(244*A(59.38,59.78))+' -19','#884131',3.4);back();back()
}
function tape(){
 background(0,.76,1.24);shade(.7);
 save();tr(W*.49,H*.46,-.04,tall?.75:1.24);
 P('M-500 -301H500V301H-500Z','#613820');box(-473,-277,946,556,'#414049');box(-461,-264,922,510,G(-400,-300,0,320,'#8a8780','#302f30'));
 for(let j of [-1,1]){
  save();tr(j*229,-43,0,.83,2.24);reel(0,0);back()
 }
 box(-367,160,734,70,'#202029');for(let j=0;j<6;j++)box(-360+j*77,166,66,56,j==1?'#bd4c32':'#d9caaa');
 label('王荔　八十九岁',211,195,29,'#fff4cc');back()
}
function breathe(){
 let p=now-62.2;
 photo(2,0,0,W,H,1.03,tall?.54:.49,.94);
 for(let j=0;j<2;j++){
 let x=tall?[-42,430][j]:[368,856][j],y=tall?[1230,1147][j]:[620,531][j];
 for(let k=1;k<6;k++){
 let f=(p*.19+k*.19)%1;let a=sin(k+f*6)*16;
 if(f>0)L('M'+(x+a)+' '+(y-f*180)+'q'+(a+14)+' -36 0 -68 t3 -65','rgba(255,244,215,'+(.19*sin(f*PI))+')',2.6)}
 }
 flecks(65)
}
function moments(i){
 desk();let q=A(69.49,70.12);if(i===3){save();tr(W*.48,H*.435,.045,1);paper(tall?782:1020,tall?811:783);back()}
 framePhoto(i,i===3?-.041:.05,W*.48,H*(i==3?.426:.435)+(i===3?812*(1-q):0),tall?732:874,i==3?1:1.04);flecks(47)
}
function night(){
 space();save();let z=A(91,96.92);tr(W*.48,H*.46,0,1.16-z*.54);
 for(let j=-12;j<=12;j++)for(let l=-15;l<=15;l++){
  let x=j*118+(l%2)*59,y=l*85;
  if(Math.abs(x)>1550||Math.abs(y)>1500)continue;
  if(j===0&&l===0)continue;
  save();tr(x,y,0,.97);
  c.globalAlpha=Math.max(.07,Math.min(.89,z*1.6-.026*Math.hypot(j,l)));
  E(0,0,35,35,'#122941','#4d7b8b',1.3);
  F('M-23 -1 L4 -5 L17 -16 L11 -2 L29 4 L10 5 L7 11 L-2 5 L-23 3Z','#c2d6cb');
  E(-21,1,2,2,'#ffbd66');back()
 }
 E(0,0,69,69,halo(0,0,69,'#e6aa7466','#ffd67a00'));
 E(0,0,36,36,'#ffd396','#fff7d3',2.8);label('41',0,0,29,'#303341','hei');back()
}
function sit(tt,headset=true,rest=false){
 t=tt;
 if(headset){actor();return}
 old=true;palette();let turn=A(8.36,10.43)-.48*A(16.6,17.4)+.25*A(18.4,18.9);ang=-.26+.212*turn+.01*sin(2*now);look=.78-1.12*turn;lip=0;smile=.02;open=(.62+.2*turn)*(1-A(8.4,8.49)+A(8.49,8.67)-A(16.51,16.6)+A(16.6,16.77));
 P('M-79 135 L-174 293 L-143 415H195L173 219Z',deep);body();
 save();tr(-6,6,ang);face();back();
 P('M90 143 Q181 158 181 301 L150 438 L-144 485 L-163 414 L49 343 L40 212 Q38 156 90 143Z',cloth);
 F('M56 260 L105 318 L65 311 L144 387 L61 349 L23 359Z',deep)
}
function closeup(x){
 const mom=x>=5.75,wide=x>=6.958;
 background(+mom,mom?(tall?.45:.63):tall?.38:.5,wide?1.03:1.17);
 if(!mom){box(0,0,W,H,'#0b172833');flecks(145,true,tall?235:515,H*.67)}
 save();
 if(wide){
 let q=U(6.98,9.84,x);
 tr(tall?626:1175-62*q,tall?428:196+45*q,0,tall?1.099-.028*q:1.12-.266*q)
 }else{
 let z=1.87+.395*U(0,5.75,x);
 tr(tall?530+72*U(6.19,6.95,x):1028,tall?620:405,0,tall?2.02-.57*U(6.17,6.94,x):z)
 }
 if(tall&&wide){P('M60 531 L245 510 L321 1240 L-327 1255 L-415 756Z','#603c31');P('M-501 688 Q-591 786 -584 1251 H143 L178 732Z','#762f2c')}
 sit(x);back();
 if(!mom){save();tr(-33+(now-78.68)*6,0,0,tall?.87:1);let y=tall?1418:794;box(-130,y,1930,750,'#292832');box(-130,y,1930,8,'#cda477');reel(140,y);reel(687,y);for(let j=0;j<7;j++)box(123+j*89,y+159,72,52,j===1?'#aa4c2e':'#c6aa86');back()}
}
function holding(){
 let q=A(106.24,110.2);let x=8.07+q*.62;closeup(x);
 let darkness=.45*A(109.51,112.18)*(1-A(112.32,113.32));
 box(0,0,W,H,'rgba(12,20,37,'+darkness+')');
}
function stampTitle(){
 save();let q=A(.23,1.18)*(1-A(4.04,4.76));c.globalAlpha=q;let x=tall?W*.454:W*.232,y=tall?H*.31:H*.42;
 box(0,0,W,H,G(0,0,tall?0:W,tall?H:120,'#081b3499','#081a3100'));
 label('试 航',x,y,tall?138:156,'#fff6d8','song','center',1.5);
 label('T R I A L    V O Y A G E',x,y+109,23,'#ffe5a7','hei');back()
}
function cut(i){return frame>=Math.round(i*24)}
