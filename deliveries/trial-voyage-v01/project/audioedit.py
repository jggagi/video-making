from pathlib import Path
import json
from scipy.io import wavfile as wf
from scipy import signal as sig,ndimage
import numpy as np
F=48000;N=F*120
plan=json.load(open('voiceplan.json'))
# Source-relative cue points, in seconds. Retain breaths between spoken phrases.
sequence=[
(9,.25,[(0,'等了两百年'),(2.3,'地球终于回信了')],[(1.68,2.21),(3.35,3.67)]),
(10,.40,[(0,'王荔后来过得好吗？')],[]),
(11,.48,[(0,'王荔已经去世一百零七年了')],[]),
(34,.31,[(0,'昨晚才寄的名单'),(2.55,'九个小时就有了回音'),(5.54,'可从这儿到地球'),(8.98,'光都得走十六年')],[(4.94,5.36),(8.45,8.85)]),
(35,.37,[(0,'四十一号殖民地寄出了三份附件'),(3.26,'发动机图纸　建城手册'),(6.14,'还有一张名单')],[(2.7,3.11)]),
(16,.25,[(0,'离开地球后出生的'),(1.56,'二百三十七万人　都在上面')],[]),
(17,.34,[(0,'头一个就是王荔'),(1.93,'她母亲王秀还附了一封信')],[]),
(45,.44,[(0,'你们说　我替女儿投了赞成票'),(4.24,'同意试航结束就关闭本船'),(7.7,'可我签字那天'),(9.6,'只是去育婴室接她')],[(.90,1.23),(3.7,4.21),(7.32,7.58),(9.23,9.57)]),
(20,.22,[(0,'我该怎么签'),(2.64,'才能只把孩子领回来？')],[(2.05,2.49)]),
(37,.48,[(0,'周青查得到她哪年结婚'),(2.4,'哪年退休'),(4.27,'可她过得好不好'),(6.1,'哪一栏也没写')],[(3.91,4.16)]),
(38,.41,[(0,'有一段采访'),(1.94,'记者忘了关录音机')],[(1.45,1.78)]),
(39,.48,[(0,'花生糖呢？'),(1.83,'藏哪儿了？')],[]),
(40,.12,[(0,'在你屁股底下呀')],[]),
(26,.43,[(0,'你年轻那会儿'),(1.54,'不是说活到七十就够了吗？')],[]),
(1,.27,[(0,'那时候我哪晓得'),(2.12,'八十九了还这么好玩')],[]),
(7,.1,[],[]),
(44,-.36,[(0,'收到录音的'),(1.62,'是王荔的母亲王秀')],[]),
(29,.21,[(0,'三个月前'),(1.22,'计算机把她和同伴们'),(3.54,'送上了一万艘模拟飞船')],[]),
(30,.20,[(0,'四十一号过了两百年'),(2.55,'赢得了这次试航')],[]),
(31,.16,[(0,'地球上　第一艘星际飞船'),(2.63,'才刚选定图纸')],[]),
(43,.27,[(0,'交付以后　三份附件会留下'),(3.77,'那一万个世界'),(5.6,'都将被清除')],[(3.28,3.67),(5.19,5.50)]),
(2,.45,[(0,'梁工'),(1.61,'另外那九千九百九十九艘船上'),(5.12,'我也生了她吗？')],[])]
at=0;voices=[];subs=[];lines=[]
for i,pause,words,cuts in sequence:
 sr,x=wf.read('audio/take-%02d.wav'%i)
 start,end={11:(2.60,9),1:(0,4.54),40:(0,2.84),7:(5.85,9.02)}.get(i,(0,20))
 rate={1:.923,40:.916,7:.96,26:.974,39:.99}.get(i,1)
 x=x[int(start*sr):int(end*sr)].astype(float)/32768
 for a,b in reversed(cuts):
  k,l=round(a*sr),round(b*sr);x[k-120:k]*=np.linspace(1,0,120);x[l:l+120]*=np.linspace(0,1,120);x=np.r_[x[:k],x[l:]]
 x=sig.resample_poly(x,2000,round(rate*1000));x[:180]*=np.linspace(0,1,180);x[-560:]*=np.linspace(1,0,560)
 f=round((at+pause)*24);e=f+len(x)/2000
 at=e/24
 voices.append([i,f,x]);lines.append(dict(take=i,startFrame=f,endFrame=int(np.ceil(e)),startSample=f*2000,samples=len(x),text=plan[i][1],pauseCuts=cuts,rate=rate,sourceIn=start,sourceOut=min(end,len(wf.read('audio/take-%02d.wav'%i)[1])/sr)))
 print(i,round(f/24,3),round(at,3))
 for j,(a,b) in enumerate(words):
  subframe=lambda v:f+round(24*(v-sum(d-c for c,d in cuts if d<=v))/rate)
  subs.append([subframe(a),subframe(words[j+1][0]) if j+1<len(words) else int(np.ceil(e)),b])
assert at <119.5
def filt(x,lo,hi):
 return sig.sosfilt(sig.butter(2,[lo,hi],fs=F,btype='bandpass',output='sos'),x)
rng=np.random.default_rng(440704)
def nband(n,a,b):
 x=filt(rng.normal(size=n),a,b);return x/x.std()
def put(a,x,k,p=0):
 a[k:k+len(x),0]+=x*(1-p);a[k:k+len(x),1]+=x*(1+p)
def unit(x):return x/np.sqrt(np.mean(x*x))
def ease(x):
 x=np.clip(x,0,1);return x*x*(3-2*x)
room=np.zeros((N,2),dtype='float32')
dialogue=np.zeros_like(room)
events=[]
for i,f,x in voices:
 a=f*2000;u=np.arange(len(x))/F
 y=unit(filt(x,95,15000))*.107
 if i in [39,40,26,1,7]:
  y=filt(y,173,5800)
  y=np.interp(u+.00044*np.sin(u*29)+.00071*np.sin(u*12),u,y)
  if i==7:
   e=ease((u-1.44)/.7);y=(y*(1-e)+filt(y,410,3060)*e*.4)*.61*(1-ease((u-2.65)/.63))
  y=np.tanh(y*2.3)*.45
 put(dialogue,y,a,-.075 if i in [39,26] else .044 if i in [7,1,2,40,10] else 0)
 if i==2:
  lip=np.zeros(360)
  for j in range(360):
   c=round((j/24-8.23)*F)
   if 0<=c<len(x):lip[j]=min(1,max(0,(np.sqrt((x[c:c+2000]**2).mean())-.01)*6))
  Path('mouth.js').write_text('const LIP='+json.dumps(np.convolve(lip,[.18,.64,.18],'same').round(3).tolist())+';')
u=np.arange(N)/F
for m in (0,1):
 room[:,m]+=nband(N,72,460)*.0024+nband(N,170,2350)*.00091
 room[:,m]+=nband(N,56,232)*.0033*(.64+.26*np.sin(u*.92))*(1-ease((u-4)/2)+ease((u-16)/2)-ease((u-24)/2))
 room[:,m]+=.002*nband(N,580,7400)*ease((u-65.45)/.45)*(1-ease((u-85.1)/1.8))
 ir=rng.normal(size=28800)*np.exp(-np.arange(28800)/3640)
 ir[:1140+m*190]=0;ir/=np.linalg.norm(ir)
 room[:,m]+=sig.fftconvolve(dialogue[:,m]*.085,ir)[:N]
def fx(time,kind,dur,g,pan=0):
 f=round(time*24);n=round(dur*F);s=np.arange(n)/F
 events.append(dict(frame=f,sample=f*2000,kind=kind,duration=dur))
 if kind=='paper':x=(nband(n,650,5400)*.53+nband(n,210,820)*.8)*np.sin(np.pi*s/dur)**2*(.8+.3*np.sin(80*s))
 if kind=='tick':x=(np.sin(1430*s)*.7+nband(n,240,3700))*np.exp(-s*60)
 if kind=='bell':x=sum(np.sin(6.283*s*h)*np.exp(-s*d)*r for h,d,r in [(980,4.7,.55),(1958,4.6,.26),(1871,5.1,.3),(2900,15,.14)])
 if kind=='shovel':x=(nband(n,230,1500)*.6+nband(n,2400,4900)*.3)*np.sin(np.pi*s/dur)**1.8
 if kind=='cloth':x=(nband(n,78,820)*.8+nband(n,1300,3900)*.18)*np.sin(np.pi*s/dur)**1.4
 if kind=='soft':x=np.sin(6.28*(93*s-20*s*s))*np.exp(-s*11)
 x*=ease(s/.002)*(1-ease((s-dur+.015)/.015))
 put(room,x*g,f*2000,pan)
for v in [(.03,'shovel',.61,.024,-.37),(1.71,'shovel',.55,.025,-.36),(4.62,'bell',1.13,.072,.15),(7.48,'cloth',.6,.014), (11.5,'tick',.2,.041),(16.81,'soft',.54,.028),(24.86,'paper',.56,.026),(27.19,'paper',.41,.016),(28.9,'paper',.55,.023),(33.99,'paper',.45,.026),(38.45,'paper',.45,.021),(43.31,'cloth',.41,.017),(49.21,'paper',.77,.009),(53.64,'tick',.14,.048),(55.71,'tick',.18,.046),(56.96,'tick',.22,.048),(61.33,'cloth',.55,.027),(65.68,'tick',.14,.087), (65.82,'tick',.21,.07),(69.31,'paper',.43,.016), (72.53,'paper',.56,.033),(72.85,'paper',.26,.014),(85.31,'cloth',.27,.015),(85.61,'tick',.1,.019),(86.01,'cloth',.55,.018),(86.67,'cloth',.28,.024),(87.14,'soft',.5,.014),(91.21,'soft',.56,.041),(106.37,'paper',.57,.022),(110.06,'tick',.2,.028),(113.8,'cloth',.7,.004)]:fx(*v)
for k in range(34):fx(66.13+k*.578,'tick',.09,.0028,-.5)
def subtime(f):
 ms=round(f/24*1000);return '00:%02d:%02d,%03d'%(ms//60000,ms//1000%60,ms%1000)
for j in range(len(subs)-1):subs[j][1]=min(subs[j+1][0],subs[j][1]+3)
srt='\n'.join(f'{i+1}\n{subtime(a)} --> {subtime(b)}\n{s}\n' for i,(a,b,s) in enumerate(subs))
for d in ['小红书','B站']:Path('../'+d+'/captions.srt').write_text(srt)
for p,k in [('timeline',dict(fps=24,totalFrames=2880,sampleRate=48000,lines=lines,subtitles=subs)),('sfx-events',events)]:Path(p+'.json').write_text(json.dumps(k,ensure_ascii=False,indent=2)+'\n')
master=(dialogue+room)*(ease(u/.035)*(1-ease((u-119.56)/.44)))[:,None]
def write(p,x):wf.write(p,F,(x*32767).round().astype('int16'))
Path('public/audio').mkdir(exist_ok=True,parents=True)
# fourfold-oversampled peak estimate, symmetric look-ahead / release envelope
z=sig.resample_poly(master.astype('float32'),4,1,axis=0)
peak=np.abs(z).reshape(N,4,2).max(axis=(1,2))
gain=ndimage.maximum_filter1d(peak,2001)
gain=np.minimum(1,.76/np.maximum(gain,.00001));gain=ndimage.uniform_filter1d(gain,851)
master=master*gain[:,None]
assert np.max(np.abs(sig.resample_poly(master,4,1,axis=0)))<.89
write('public/audio/master.wav',master)
