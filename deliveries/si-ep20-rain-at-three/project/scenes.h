void wash(double k){show("dark",540,960,1,0,k);}
void rain(double amount){show("tiny",540,960,540,0,1,960,2,amount);}
void ripple(double x,double y,double radius,double p,double a=1){
 if(p<0||p>1)return;
 show("ripple",x,y,radius*(.12+.88*sqrt(p)),0,(1.-p)*a);
}
void river(double y,double intensity,double pan=0){
 show("water",540, y+456,1.04,0,1,1.02);
 show("lane",540+pan*.15,y+621,1.12,0,.44,.648,1);
 for(int i=0;i<54;i++){
  double p=fract(.58*T+rn(i+400));
  ripple(rn(i*5+236)*1172-40,y+10+rn(i+41)*(1900-y),.12+.4*rn(i+113),p,.34*intensity);
 }
}
void boat(double x,double y,double z,double a=0,int j=0,double alpha=1){
 show(j==0?"boat":j==1?"boat2":"boat3",x,y+z*197,z,-a,.23*alpha,z,1);
 show(j==0?"boat":j==1?"boat2":"boat3",x,y+sin(T*4+j)*z*5,z,a+.035*sin(T*3+z),alpha);
}
void poster(string name,NSString* top,NSString* bottom,double size){
 art(name,1030,421,[=]{
  text(top,513,142,size,cream,@"STSongti-SC-Bold",3);
  text(bottom,513,303,size+8,yellow,@"STSongti-SC-Bold",3);
 });
}
void textcard(string name,NSString *message,double size,int c=cream){
 art(name,1060,170,[=]{text(message,530,120,size,c,@"PingFangSC-Semibold",2);});
}
void titleSmall(){
 art("logo",910,85,[]{
  text(@"一 眼 万 年     /     S 0 4     +     E P . 2 0",455,52,26,cream,@"PingFangSC-Semibold",1.5);
  line(58,42,175,42,cream,1.3,.75);line(732,42,856,42,cream,1.3,.75);
 });
}
void drawScene(int f,bool cover){
 static bool ready=false;if(!ready){assets();titleSmall();ready=true;}
 double x=T,osc=sin(T*1.22),breath=sin(T*.6);
 double rainAmt=0,fade=0;
 if(T<4.6||cover){
  double k=at(0,4.6);
  show("lane",514+22*breath,829,1.14+.04*k);
  river(1024,.8);
  show("halo",565+22*osc,817,1.85,0,.58);
  if(cover){
   human(true,346,1225, .726,0,-.32,.12);human(false,616,1218,.78,0,.86,-.16);
   boat(540,1423,1.25,-.072);rain(.83);show("shade",540,310,1,PI,.93);
   show("logo",533,289);
   poster("ct",@"凌晨三点",@"我带女儿去淋雨",116);show("ct",524,487,.895);
   return;
  }
  human(false,393-19*k,1294+20*k,1.25+.07*k,0,.3+.87*at(.12,2.3),-.07-.11*k);
  boat(710+78*k,1155+14*osc,.74,-.08);rainAmt=.88;
  show("shade",540,231,1,PI,.75);
  textcard("hook",@"她七岁了，没淋过雨",73);
  show("hook",519,376-27*k,.97,0,1-at(3.55,4.51));
  show("logo",519,247-22*k,.95,0,1-at(3.55,4.51));
 }else if(x<13.3){
  double p=at(4.6,13.6);show("sky",490+111*p,1010+45*p,1.14+.09*p);
  river(1360,.4);rainAmt=.65*at(10,12);
  art("top",960,450,[]{
   text(@"凌晨三点的雨",480,201,128,cream,@"STSongti-SC-Bold",8);
   text(@"R A I N     A T     T H R E E",480,280,28,ice,@"Menlo",2);});
  show("shade",540,242,1,PI,.56*(1-at(8.5,9.3)));
  show("top",520,406-64*p,1,0,at(4.6,5.3)*(1-at(8.5,9.3)));
  art("schedule",852,429,[]{
   box(8,5,830,392,33,0x071c30,.94);
   text(@"城市天气计划     /     夜间降雨",421,100,39,ice,@"PingFangSC-Regular",4);
   text(@"03:00",410,319,218,yellow,@"DINAlternate-Bold",4);
   rect(83,353,673,3,0x6bc8c9);rect(317,344,83,20,red);
  });
  show("schedule",540,832+90*(1-at(8.9,10)),.94+at(9,13)*.08,0,at(8.95,9.75));
 }else if(x<20.5){
  double p=(T-13.3)/7.2;show("sky",580-p*95,838,1.16);
  show("rail",540,1284,1.1);
  double cx=lerp(-405,1510,ease(p+.05));
  show("halo",cx+414,886,1,0,.68);show("tram",cx,873+1.5*sin(T*12),1.08);
  rainAmt=.25;
 }else if(x<25.9){
  double p=at(20.5,26);show("sun",548-20*p,820,1.20+.07*p);show("rail",566,1410,1.12);
  for(int j=0;j<3;j++){show("tram",1700-450*j-249*(x-20.5),1001,.492);}
  art("years",900,325,[]{box(131,48,633,239,31,cream,.92); text(@"连续七年",450,156,82,navy,@"STSongti-SC-Bold",6);text(@"早高峰降雨   0 次",449,239,43,navy,@"PingFangSC-Semibold",4);});
  show("years",532,364-35*p,.92,0,.93);
 }else if(x<37.77){
  double p=at(26,38);
  show("sun",508,890,1.16);show("window",541,936,1.08);
  human(false,449+40*p,1492,1.68,0,1.55,.15+.11*osc);
  show("table",540,1682,1.14);
  double fold=at(28.85,30.18);
  show("ticket",523,1110-125*fold,.85-.2*fold,.12*osc,.99*(1-fold),.74*(1-.99*fold));
  show("boat",530+62*breath,1098-32*at(31,36),.84+.17*fold,.08*osc,fold);
  if(x>30)show("halo",555,1010,.85,0,.23*fold);
 }else if(x<46.05){
  double p=at(37.77,45.93);show("sun",525,782,1.22);show("table",540,1050,1.14,0,1,1.79);
  show("bowl",531,930,1.02-.07*p,.04*breath);
  double turn=at(41.85,44.23),back=at(44.23,46.12);
  for(int i=0;i<3;i++)ripple(463+62*osc,856,.79,fract(.66*x+i*.33),.74);
  show("boat",356+405*turn-133*back,831+26*osc,.65,.07*sin(2*x)+.19*back,at(39.2,40.5));
 }else if(x<54.25){
  double p=at(46,54.6);
  show("sun",525,878,1.21);show("window",541,994,1.06);wash(.25);
  human(false,415,2017,2.30,0,.66,.09-.3*at(46.3,48.8)+.015*osc);
  show("table",540,1880,1.12);
  show("boat",584,1151+13*osc,.88,.05*breath);
 }else if(x<61.3){
  double p=at(54.25,61.3);
  show("sky",492,980,1.14);show("window",542,955,1.1);wash(.46);
  show("table",540,1740,1.19);show("halo",492,850,2.9,0,.43);
  double scale=.86+.105*p;
  show("clock",539,878,scale);
  show("needle",539,878-19*scale,scale,(-7+floor((T-54.25)*1.07))*PI/30);
  textcard("time",@"02 : 59",72);show("time",540,337-14*p,1,0,at(56.45,57.22));
 }else if(x<66.12){
  show("lane",554+25*breath,848,1.14);river(1207,0);
  human(true,336,1216,.94,0,-.31,.17);human(false,642,1243,.82,0,.93*at(63,66),-.33);
  show("boat",695,979+sin(T*3)*6,.34,.11);
  show("shade",540,154,1,PI,.42);show("logo",530,256,.94,0,.86);
 }else if(x<72.02){
  show("lane",500,860,1.25);wash(.49);
  double k=at(66,70.5);
  show("palm",410,1082-147*k,.93,.08-.11*k);
  for(int i=0;i<3;i++){
   double hit=i==0?67.95:i==1?69.25:70.44;
   double ox=471+55*i,oy=1014-101*at(66,70.5);
   double v=clamp01(1+(T-hit)/1.18);
   show("drop",ox+112*(1-v),60+v*v*(oy-60),.67,-.14,v>.01&&v<1);
   ripple(ox,oy,.34,(T-hit)/.81,.83);
  }
  rainAmt=at(69,72);
 }else if(x<82.5){
  double p=(x-72)/10.5;
  show("lane",559-89*p,643,1.37+.18*p);river(780-125*p,1);
  if(x<77.1){
   human(false,428,1088, .95+.05*p,0,1.28,-.17);
   boat(673+20*osc,1100,.73,-.1);
  }else{
   double k=at(77,82.5);
   show("leg",174-97*k,614,2.44,.04);show("leg",431-96*k,648,2.44,-.11);
   show("coat",278-97*k,177,2.48,.062);
   ripple(459-97*k,843,.59,fract(x*.76));ripple(190-97*k,802,.49,fract(x*.77));
   double x1=lerp(165,795,k),y1=1058+113*sin(k*PI*1.15);
   ripple(x1-101,y1+91,.92,fract(T),.8);
   boat(x1,y1,1.03-.2*k,-.08+.11*osc);
  }
  rainAmt=1.03;
 }else if(x<91.88){
  double p=(x-82.5)/9.38,stop=at(87.85,89.8);
  show("lane",770-473*p,895,1.5);river(1123,1);
  human(true,149+171*p,1212,.94,1-stop,0,.11+.07*osc);
  human(false,462+175*p,1206,.83,1-stop,.7*stop,-.06);
  for(int j=0;j<5;j++)ripple(430+60*j+138*p,1205+19*rn(j),.26,fract(T*1.7+j*.2),1-stop);
  boat(754+133*p,1286,.45+.04*osc,-.13);rainAmt=.78;
 }else if(x<103.41){
  double p=(x-91.88)/11.53;
  show("lane",553+14*breath,526+181*p,1.19);river(665+171*p,1);
  for(int j=0;j<17;j++){
   double k=clamp01((x-91.8-j*.278)/4.6);
   double alpha=at(91.82+j*(j<2?1.36:.30)+min(1.,j*.25),92.67+j*(j<2?1.36:.30)+min(1.,j*.25));
   double s=.185+int(j/4)*.043+.045*p;
   double xx=lerp(516+180*(rn(j+37)-.5),113+(j%4)*256+61*rn(j*56+6),k)+42*sin(j*5+T*.9);
   double yy=lerp(669+177*p,729+int(j/4)*127+rn(j*4+1)*24+155*p,k);
   boat(xx,yy,s,.13*sin(j*311+T*.6),j%3,alpha);
  }
  if(T>97.6)for(int i=0;i<8;i++)show("halo",87+rn(i+42)*912,477+rn(i+87)*261,.27,0,.92*at(98+i*.53,98.41+i*.53));
  rainAmt=.71;
 }else{
  double p=at(103.4,120);show("sun",563-92*p,872,1.16+.051*p);wash(.17);
  show("table",540,1920,1.21);show("boat",817+33*osc,1576,.58,.07*breath);
  double k=at(112.33,113.08);
  show("card",528-1120*k,800+14*osc,.933,.018*breath,1-k);
  show("mark",238-1120*k,865+14*osc, .92,-.05,(1-k)*at(111,111.5));
  show("end",528+1100*(1-k),791+14*osc,.938,-.013*breath,k);
  show("answer",527,780+14*osc,.93+.06*at(118.06,119.88),-.05,at(117.99,118.33));
  rainAmt=.10*(1-p);
 }
 rain(rainAmt);
 show("shade",540,1541,1,0,.84);
 for(NSDictionary* c in captions){
  if(f<[c[@"startFrame"] intValue]||f>=[c[@"endFrame"] intValue])continue;
  NSString* txt=c[@"text"];string key="cc"+to_string([c[@"startFrame"] intValue]);
  art(key,1000,145,[=]{
   text(txt,500,96,52,deep,@"PingFangSC-Semibold",1,0,.9);
   text(txt,500,93,52,0xfff5d9,@"PingFangSC-Semibold",1);
  });
  show(key,510,1379);
 }
 if(x>115.3){textcard("fiction",@"一眼万年   ·   科幻虚构   /   EP.20",30,ice);show("fiction",506,1194,1,0,at(115.4,116.3));}
}
