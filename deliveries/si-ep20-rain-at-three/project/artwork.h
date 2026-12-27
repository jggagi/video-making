// All coordinates in a 1080x1920 design grid, rasterized at 2x on the GPU.
const int navy=0x0b2032,deep=0x0a1930,ice=0xc3e7de,cream=0xffebc2,yellow=0xffc33d,red=0xf45135;
void building(double x,double y,double w,int row,int seed,bool day){
 int dark[4]={0x418399,0x265e77,0x163e58,0x0c283d},dusk[4]={0xe0a375,0xc17e65,0x814055,0x3e3142};
 auto col=day?dusk:dark;double step=16+row*7,h=1540-y;
 rect(x,y,w,h,col[row]);rect(x+w*.7,y,w*.3,h,deep,.22);
 rect(x-2,y-3,w+4,5,deep,.45);
 rect(x+w*.1,y-14,w*.42,12,col[row]);
 if(rn(seed)>.4){line(x+w*.2,y,x+w*.2,y-67,col[row],3);line(x+w*.2-9,y-42,x+w*.2+24,y-42,col[row],3);}
 for(int j=0;j*step*1.55<h-23;j++){
  if(row>=2&&j%3==0)rect(x,y+step*j*1.55+1,w,4,deep,.4);
  for(int i=0;i<int((w-7)/step);i++){
   int n=seed*451+i+93*j;
   double xx=x+7+i*step,yy=y+12+j*step*1.55;
   bool lit=rn(n)>(day?.94:.73);
   int c=lit?(rn(n+13)>.55?0xffca74:0xffeeaf):(rn(n+45)>.44?0x71c2cf:deep);
   rect(xx,yy,step*.63,step*.84,c,lit?.85:.32);
   if(lit){rect(xx+step*.28,yy,2,step*.85,navy,.4);rect(xx,yy+5,step*.64,2,navy,.22);glow(xx+5,yy+9,27,c,.17);}
   if(row==3){rect(xx-2,yy+step*.85,step*.77,3,0x2c5b67);if(rn(n+1)>.72){rect(xx,yy+step,step*.5,10,0x214553);ring(xx+8,yy+step+5,4,4,navy,1.4);}}
  }
 }
}
void city(bool dawn,bool close){
 gradient(0,80,0,1280,dawn?0xf5966d:0x09203d,dawn?0xffe5a2:0x55b4bd);
 glow(642,735,630,dawn?0xffda8c:0x9dd9d3,.39);
 if(!dawn)for(int i=0;i<96;i++)oval(rn(i+42)*1080,rn(i+205)*640,1.4,1.4,cream,.1+.4*rn(i));
 if(dawn){oval(706,597,174,174,0xffedb2);glow(712,626,332,0xffe3ac,.32);}
 else {oval(707,486,94,94,0xfaffdf,.86);glow(700,480,241,0xc5f4e8,.4);}
 for(int j=0;j<7;j++){
  int seed=42+j;double cy=307+rn(seed)*410,cx=rn(seed+40)*1340-130;
  for(int i=0;i<32;i++)oval(cx+i*12,cy-8*rn(i+seed),80,5+26*rn(i*7+seed)*sin(i*PI/32),dawn?cream:0x46849b,.08);
 }
 for(int j=0;j<3;j++){
  double x=-70;
  for(int i=0;x<1090;i++){
   int k=73*j+i+155;double w=61+rn(k)*128;
   double y=600+j*171+260*rn(k*33)-abs(x-555)*.28;
   if(close)y+=80;
   building(x,y,w,j,k,dawn);x+=w-2;
  }
 }
 if(close){
  building(-64,274,277,3,733,dawn);building(921,106,237,3,276,dawn);
  building(815,642,142,3,488,dawn);building(165,730,155,3,343,dawn);
  for(int k=0;k<3;k++){
   save();move(0,70*k);path("M -20 153 Q 484 676 1100 281",navy,.9,5-k);restore();
  }
  path("M 0 500 Q 250 723 480 681 Q 910 595 1100 890",navy,.9,3);
  rect(96,355,23,975,deep);rect(69,393,185,13,deep);rect(48,438,137,9,deep);
  for(int j=0;j<5;j++)box(82+j*35,379,9,20,4,navy);
  rect(916,703,12,760,navy);path("M 919 720 Q 910 597 783 691",navy,1,12);
  glow(780,700,128,0xffb232,.6);oval(780,701,26,13,0xffedb3);box(741,675,75,23,9,navy);
  for(int i=0;i<2;i++){
   double xx=i?959:33;box(xx,673,77,222,8,i?0xb94639:0x176a79);box(xx+4,678,69,211,5,i?red:0x1a8190);
   text(i?@"食":@"洗",xx+39,751,43,cream);text(i?@"堂":@"衣",xx+39,813,43,cream);
   line(xx+18,852,xx+59,852,cream,2);
  }
 }else{
  for(int k=0;k<3;k++){save();move(0,k*31);path("M -10 410 Q 660 737 1120 315",navy,.72,3);restore();}
 }
 rect(0,1280,1080,660,navy);rect(0,1268,1080,15,0x406171);
}
void paperboat(int color){
 path("M 12 119 L 130 68 L 366 77 L 492 118 L 267 170 Z",0x901f2b);
 path("M 76 136 L 238 7 L 292 151 Z",cream);
 path("M 238 7 L 384 135 L 242 168 Z",0xff9862);
 path("M 239 8 L 186 120 L 238 119 Z",0xffbf7d);
 path("M 9 110 L 246 158 L 433 209 L 92 212 Z",color);
 path("M 92 212 L 492 108 L 406 211 Z",color);
 path("M 91 212 L 492 108 L 406 211 Z",navy,.26);
 line(10,110,259,160,0xffbd83,3);line(490,108,95,211,cream,2,.68);
 path("M 401 146 L 428 144 L 413 157 Z",cream,.5);
 for(int i=0;i<9;i++)line(121+i*6,151+i*.8,122+i*6,159+i*.8,cream,2,.65);
}
void girlHead(bool blink){
 // Yellow hood, dark fringe, side-lit cheek.
 path("M 42 297 Q 19 267 54 193 C 26 92 85 21 190 18 Q 277 19 322 92 Q 370 110 381 132 L 318 151 Q 320 284 220 319 L 122 335 Z",0xae5626);
 path("M 51 273 Q 38 259 61 204 C 32 108 99 10 197 19 Q 277 24 322 92 Q 371 110 385 134 Q 245 88 202 182 Q 174 256 232 306 Q 138 354 51 273 Z",yellow);
 path("M 79 121 C 100 51 185 20 246 45 Q 149 41 79 121 Z",0xffeb9c);
 path("M 58 236 Q 103 276 198 241 Q 185 268 231 306 Q 150 346 53 273 Z",0xf39a19);
 path("M 195 290 Q 128 179 222 109 Q 307 76 351 129 Q 313 127 305 144 L 269 287 Z",0x402434);
 path("M 198 244 Q 161 204 183 175 Q 191 153 217 172 Q 232 103 311 132 Q 327 152 318 185 L 339 208 L 320 214 Q 319 262 288 278 Q 265 290 237 281 L 234 304 L 193 300 Z",0xffbe85);
 path("M 173 132 Q 246 58 336 126 Q 309 119 287 114 L 301 146 Q 279 146 260 128 Q 256 166 229 187 L 226 151 Q 194 261 217 275 Q 126 249 173 132 Z",0x232437);
 path("M 228 100 Q 272 83 309 107 Q 241 103 216 133 Z",0x4a3437);
 oval(212,205,16,22,0xffbd83);oval(211,204,8,11,0xde7656);
 oval(274,224,22,11,0xf57254,.55);if(blink)path("M 283 185 Q 293 194 304 185",navy,1,4);else{oval(293,183,7,12,0x291f33);oval(295,179,2.6,3,cream);}
 path("M 272 164 Q 282 157 294 161",navy,1,4);
 path("M 303 238 Q 311 240 317 233",0x9e433e,1,3);
 for(int i=0;i<3;i++)oval(259+7*i,218+i%2*4,1.5,1.5,0xd45837);
 path("M 230 53 Q 146 83 128 189 Q 126 255 96 277",0xc7771d,.5,2);
}
void littleCoat(){
 path("M 121 31 Q 170 7 237 54 Q 279 123 324 270 L 273 290 L 270 264 L 254 295 Q 127 320 16 277 Q 86 129 121 31 Z",0xd88616);
 path("M 139 16 Q 198 27 235 65 Q 265 130 286 263 Q 208 298 83 272 L 125 126 L 60 231 Q 78 112 139 16 Z",yellow);
 path("M 156 62 Q 172 113 126 183 L 144 249 L 112 245 L 81 214 L 103 120 Z",0xe89916);
 path("M 215 54 Q 241 171 249 269",0xc0761f,1,3);
 for(int i=0;i<4;i++)oval(225+i*6,102+i*45,5,5,0x79512c);
 path("M 81 17 Q 163 30 246 20 L 251 61 Q 179 92 83 56 Z",0xd7432d);
 path("M 61 19 Q 130 2 235 19 L 245 39 Q 157 60 57 42 Z",red);
 path("M 106 30 Q 82 85 8 85 L 32 67 L 13 52 Q 62 60 106 30 Z",0xba3024);
 line(148,198,205,189,0x986225,4);
}
void fatherHead(){
 path("M 50 75 Q 42 16 140 27 Q 182 34 218 78 L 207 122 L 224 150 L 205 154 Q 198 217 148 206 L 134 252 L 67 246 L 84 166 Z",0xe7a475);
 path("M 194 180 Q 161 213 105 150 L 98 234 L 143 215 Q 183 224 194 180 Z",0x82474a);
 path("M 63 167 Q 9 110 28 65 L 16 69 L 44 33 Q 94 -6 180 19 L 173 7 L 237 34 L 226 82 L 194 76 L 182 58 Q 162 83 126 78 L 117 121 L 97 129 L 85 155 Z",0x101e31);
 path("M 44 68 Q 66 14 148 29 Q 95 25 44 68 Z",0x354356);
 oval(107,135,15,20,0xe7a475);oval(171,117,4,8,deep);
 line(154,102,181,99,deep,5);line(183,173,196,169,0x712c34,3);
 ring(174,124,24,25,navy,4);line(115,114,151,120,navy,4);
}
void figures(){
 art("girl",400,350,[]{girlHead(false);});art("blink",400,350,[]{girlHead(true);});art("coat",340,324,littleCoat);
 art("dad",250,260,fatherHead);
 art("jacket",380,490,[]{
  path("M 7 462 Q 26 152 87 56 Q 122 12 244 28 Q 309 65 307 156 L 369 456 L 231 476 L 215 406 L 186 474 Z",0x112c40);
  path("M 151 64 L 260 19 Q 325 152 343 424 L 236 444 L 221 359 L 185 459 L 117 427 Z",0x225267);
  path("M 103 98 L 82 22 L 261 12 L 292 81 L 223 142 Z",0x417482);
  path("M 227 76 L 255 56 L 268 423",navy,.9,4);
  path("M 103 15 Q 190 47 271 28 L 277 69 Q 220 98 90 56 Z",0xb64431);
  for(int i=0;i<5;i++)oval(263+i*4,138+i*57,6,6,0xb49b65);
  line(108,298,195,284,0x436978,5);
 });
 for(int big=0;big<2;big++){
  double len=big?305:170;
  art(big?"dadleg":"leg",114,len+32,[=]{
   path("M 26 5 L 83 9 L 77 96 L 36 96 Z",navy);
   box(30,8,50,len-37,14,big?0x112232:0xc27858);
   box(22,1,66,big?len-73:len*.5,13,big?0x142837:0x983622);
   box(30,len-47,47,49,12,0xeaae7b);
   box(26,len-20,82,23,11,0xf6b880);
  });
  art(big?"dadArm":"arm",110,big?347:225,[=]{
   int len=big?334:212;
   box(25,len-77,53,74,25,0xffbd87);
   oval(77,len-45,12,23,0xf1a870);
   box(10,4,86,len-41,39,big?0x1d475b:0xee9c18);
   box(21,5,74,len-62,35,big?0x2d6175:0xffc742);
   box(8,len-77,91,33,5,big?0x173d52:0xf5ac1a);
   oval(73,len-62,5,5,0x804929);
  });
 }
}
void limb(string name,double x,double y,double scale,double a,double height){double d=scale*(height*.5-30);show(name,x-sin(a)*d,y+cos(a)*d,scale,a);}
void human(bool dad,double x,double foot,double s,double run=0,double reach=0,double tilt=0){
 double k=T*(dad?8:10.7)+(dad?1:0),lean=run*.12;
 double up=foot-s*(abs(sin(k))*14*run+sin(T*2)*2);
 for(int b:{-1,1}){
  double a=run*.72*b*cos(k)-b*.05;
  limb(dad?"dadleg":"leg",x+s*b*38,up-(dad?274:140)*s,s,a,dad?337:202);
 }
 show(dad?"jacket":"coat",x,up-(dad?413:266)*s,s,-lean);
 double hx=x+(dad?4:10)*s+lean*s*200;
 show(dad?"dad":(fract((T+.73)/4.79)<.026?"blink":"girl"),hx,up-(dad?733:533)*s,s,tilt+.022*cos(T*2.8)-lean);
 limb(dad?"dadArm":"arm",x-(dad?58:14)*s,up-(dad?546:324)*s,s,-.06+sin(2*T)*.045+run*.97*cos(k)-reach,dad?347:225);
}
void assets(){
 art("tiny",2,2,[]{rect(0,0,2,2,navy);});
 art("sky",1080,1920,[]{city(false,false);});
 art("lane",1080,1920,[]{city(false,true);});
 art("sun",1080,1920,[]{city(true,false);});
 art("dark",1080,1920,[]{rect(0,0,1080,1920,deep);});
 art("shade",1080,820,[]{gradient(0,0,0,510,deep,deep,0,.9);});
 art("halo",500,500,[]{glow(250,250,250,0xffbf46,.58);glow(250,250,100,0xffd969,.54);});
 art("water",1160,920,[]{gradient(0,0,0,920,0x25627a,0x0c263b);for(int i=0;i<1250;i++){
  double x=1160*rn(i*5+13),y=920*rn(i*7+98);line(x,y,x+4+65*rn(i*7+88),y,rn(i)>.53?0x68b4c2:navy,1+3*rn(i+3),.09+.42*rn(i*9+12));
 }});
 art("ripple",400,122,[]{for(int i=0;i<3;i++)ring(200,61,190-i*24,53-i*9,i==0?ice:0x9ed4df,3.5-i*.6,.92-i*.25);});
 art("drop",72,110,[]{path("M 33 2 Q 77 69 60 92 Q 30 121 10 91 Q -1 70 33 2 Z",0xc9eff5,.96);oval(23,72,6,11,0xffffff);});
 art("boat",500,224,[]{paperboat(0xff4228);});art("boat2",500,224,[]{paperboat(0xffd264);});art("boat3",500,224,[]{paperboat(0xffedd8);});
 figures();
 art("window",1080,1920,[]{
  rect(0,0,1080,139,navy);rect(0,0,120,1920,navy);rect(926,0,154,1920,navy);
  rect(487,0,23,1365,navy);rect(0,584,1080,24,navy);rect(0,1190,1080,730,0x432f3b);
  rect(0,1200,1080,50,0xc06643);rect(0,1200,1080,6,0xffb959);
  for(int i=0;i<16;i++){int x=62*i;line(x,1265,x-280,1920,0x311d32,6,.6);}
  path("M 0 0 L 371 0 Q 321 490 147 757 L 215 1217 L 0 1241 Z",0xb95236);
  path("M 0 0 L 210 0 L 130 767 L 143 1172 L 0 1243 Z",0x8a3631);
  path("M 32 0 Q 74 490 105 799 M 130 0 Q 180 500 107 765 M 262 0 Q 225 580 115 777",0xeda459,.54,8);
  path("M 1080 0 L 837 0 Q 867 385 989 793 L 890 1210 L 1080 1235 Z",0xa64c39);
  for(int i=0;i<5;i++)line(850+46*i,0,1004+9*i,784,0x662f38,12,.6);
  rect(0,727,166,36,0xd7973d);rect(953,739,142,36,0xd7973d);
 });
 art("rail",1160,680,[]{
  rect(0,45,1160,16,navy);rect(0,83,1160,12,navy);rect(0,195,1160,29,0x291f32);
  for(int x=0;x<1160;x+=83)rect(x,0,8,215,navy);
  for(int x=0;x<1160;x+=356){rect(x,209,48,474,navy);line(x+8,282,x+117,216,navy,30);}
 });
 art("tram",904,229,[]{
  box(8,3,888,196,39,0xffd780);box(8,114,888,75,20,0xbd4933);rect(8,111,888,18,red);
  for(int i=0;i<10;i++){
   box(24+87*i,29,77,76,12,navy);box(28+87*i,32,69,67,9,0x318494);
   line(40+87*i,34,33+87*i,61,ice,3,.6);
  }
  for(int i=0;i<4;i++){oval(125+218*i,190,24,24,navy);oval(125+218*i,190,12,12,0x567484);}
  oval(866,149,18,13,cream);glow(872,149,55,cream,.74);
  text(@"末 班 车",455,171,28,cream);
 });
 art("table",1080,1170,[]{gradient(0,0,320,1110,0xc98454,0x582b32);for(int i=0;i<450;i++){
  double x=1100*rn(i*3),y=1170*rn(i*8+4);line(x,y,x+12+rn(i+89)*213,y,0x632d32,2,.08+rn(i*9)*.14);
 }for(int i=0;i<7;i++)line(0,30+i*196,1080,30+i*196,0x71332e,3,.6);});
 art("ticket",810,394,[]{
  box(10,10,790,374,17,0xe3452e);box(27,26,756,343,12,0xffb473);box(33,32,744,331,10,0xef5135);
  for(int i=0;i<24;i++)line(620,36+i*14,620,42+i*14,cream,3);
  text(@"城 市 轨 道 交 通",86,101,26,cream,@"PingFangSC-Semibold",3,-1);
  text(@"末 班 车",83,237,84,cream,@"STSongti-SC-Bold",5,-1);
  text(@"ONE WAY     •     023671",87,313,28,cream,@"Menlo",1,-1);
  for(int i=0;i<31;i++)rect(655,74+i*8,81,2+rn(i)*4,navy,.67);
 });
 art("bowl",1000,697,[]{
  oval(528,441,467,249,0x3f1e2c,.59);
  path("M 17 244 L 985 244 L 887 495 C 784 728 161 706  90 495 Z",0x9ac4b9);
  oval(500,260,488,255,0xeee5bf);ring(500,260,476,245,0x217e90,11);
  oval(500,257,453,220,0x539ca9);oval(500,293,436,183,0x79bfba);
  path("M 116 312 Q 183 200 464 177 Q 725 139 907 277 Q 560 117 244 372 Z",ice,.32);
  path("M 43 354 Q 287 695 945 390",0x508891,.68,8);
  path("M 183 491 Q 286 555 415 553",cream,.77,10);
 });
 art("clock",850,820,[]{
  oval(425,455,407,356,0x1b2230,.55);
  for(int j:{-1,1}){
   save();move(424+242*j,141);CGContextRotateCTM(g,j*.62);oval(0,0,154,89,0xb13d2c);oval(0,-20,153,75,red);line(-78,-66,-12,-81,cream,7);restore();
   line(424+192*j,673,424+251*j,779,navy,34);
  }
  oval(425,410,359,357,0x8e3029);oval(425,391,351,351,red);oval(425,391,319,319,cream);ring(425,391,311,311,navy,4);
  for(int i=0;i<60;i++){
   double a=i*PI/30;line(425+sin(a)*295,391-cos(a)*295,425+sin(a)*(i%5?286:266),391-cos(a)*(i%5?286:266),navy,i%5?2:7);
   if(i%5==0)text([NSString stringWithFormat:@"%d",i?i/5:12],425+sin(a)*233,410-cos(a)*233,52,navy,@"DINAlternate-Bold");
  }
  text(@"夜  雨",425,537,24,0x9e6b54);
  line(425,391,573,383,navy,18);line(425,391,399,144,navy,11);
 });
 art("needle",24,658,[]{line(12,42,12,388,0xb42f1d,6);oval(12,329,19,19,0xb42f1d);});
 art("palm",1050,680,[]{
  path("M 0 524 L 319 337 Q 425 289 461 200 L 541 89 Q 579 39 614 69 Q 637 91 614 138 L 569 233 Q 637 224 723 174 L 917 62 Q 961 35 980 65 Q 996 94 957 124 L 743 269 L 990 144 Q 1025 133 1039 161 Q 1052 190 1013 216 L 780 350 L 967 285 Q 1028 276 1021 326 Q 1015 353 956 381 L 818 453 Q 964 408 969 447 Q 988 505 744 578 Q 642 609 504 591 L 145 685 L 0 683 Z",0xf9ad78);
  path("M 0 581 L 353 421 Q 460 392 507 350 Q 512 419 734 456 Q 847 446 957 415 Q 970 485 711 558 Q 587 584 502 557 L 201 689 L 0 680 Z",0xcb6350);
  path("M 478 359 Q 550 266 719 269 M 525 438 Q 625 469 685 460 M 808 316 L 923 252 M 825 396 L 967 332",0xaa4f44,.8,7);
  path("M 0 379 L 286 284 L 427 636 L 320 680 L 0 680 Z",yellow);line(266,326,385,650,0xd67032,21);
 });
 art("card",865,918,[]{
  box(16,26,842,881,42,0x3f1527,.32);box(5,5,842,885,39,0xffefd1);
  text(@"城 市 气 象 局",77,107,35,0x377584,@"PingFangSC-Semibold",4,-1);
  text(@"03:00",770,112,55,navy,@"DINAlternate-Bold",2,1);
  line(77,160,769,160,navy,3);text(@"昨夜的雨，",75,304,74,navy,@"STSongti-SC-Bold",3,-1);
  text(@"耽误您了吗？",75,407,74,navy,@"STSongti-SC-Bold",3,-1);
  ring(112,535,26,26,navy,5);ring(413,535,26,26,navy,5);
  text(@"有",173,552,50,navy);text(@"没有",509,552,50,navy);
  line(81,643,763,643,navy,1,.4);text(@"天气服务回访   /   07",79,811,27,0x43757b,@"PingFangSC-Regular",2,-1);
 });
 art("mark",100,92,[]{path("M 6 40 L 36 78 Q 72 21 95 9",red,1,13);});
 art("end",880,852,[]{
  box(24,30,842,811,38,navy,.22);box(8,8,842,811,38,0xffefd1);
  text(@"耽误了多久？",428,203,68,navy,@"STSongti-SC-Bold",6);
  line(125,576,730,576,navy,3,.6);
  text(@"城 市 气 象 局    /    03:00",425,710,26,0x427883,@"PingFangSC-Semibold",2);
 });
 art("answer",666,319,[]{text(@"七年",333,235,206,0xb43829,@"STSongti-SC-Bold",10);});
}
