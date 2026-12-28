import numpy as np,json
from scipy import signal as sig,ndimage as ndi
from scipy.io import wavfile
F=48000;dur=46;N=F*dur
rng=np.random.default_rng(41)
def put(p,data):open(p,'w').write(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
def write(path,x):wavfile.write(path,F,(x*32767).round().astype('int16'))
def fx(x,l,h):
 return sig.sosfilt(sig.butter(3,[l,h],btype='band',fs=F,output='sos'),x)
def fade(t,a,b):return np.clip((t-a)/(b-a),0,1)
def rms(x):return np.sqrt(np.mean(x*x))
def norm(x):return x/rms(x)
def sl(x):return int(round(x*F))
def span(a,b):return np.arange(sl(b)-sl(a))/F
def noise(t,l,h):return norm(fx(rng.standard_normal(len(t)),l,h))
def wave(t,f):return np.sin(np.pi*2*(t*f))
def ramp(t,d,k=.01,n=.2):return fade(t,0,k)*fade(-t,-d,n-d)
room=np.zeros((N,2));words=room.copy();woman=np.zeros(N)
def lay(dest,start,x,lr=0):
 i=sl(start); n=min(len(x),len(dest)-i)
 dest[i:i+n]+=x[:n,None]*np.array([1-lr,1+lr])**.5
cuts=[];clips=[]
def play(file,a,b,pos,role,vol,rate=1):
 sr,v=wavfile.read('dry/'+file+'.wav')
 x=v[round(sr*a):round(sr*b)]/32768
 x=sig.resample_poly(x,2000,int(rate*1000));t=np.arange(len(x))/F
 x=fx(x,80 if role!='王荔' else 280,12500 if role!='王荔' else 4700)
 x*=ramp(t,len(t)/F,.008,.022)
 x=norm(x)*vol
 if role=='王秀':
  woman[sl(pos):sl(pos)+len(t)]=x
  clips.append(file)
 if role=='王荔':x=np.tanh(2.6*x)*.44*(1+.023*wave(t,4.8))
 lay(words,pos,x,0 if role!='梁工' else -.19)
 for j,delay in enumerate([.039,.071,.092,.141,.186,.26,.321,.45,.62]):
  lay(words,pos+delay,x*(.12 if role=='梁工' else .058)*np.exp(-j*.38),(-1)**j*.67)
 cuts.append([role,file,a,b,pos,pos+len(t)/F])
play('archive',0,5.76,.62,'王荔',.085,.887)
play('0001',0,2.34,9.48,'王秀',.070)
play('0001',2.34,7.47,17.42,'王秀',.061)
play('b0003',0,7.28,22.84,'梁工',.065)
play('0001',7.47,10.85,30.5,'王秀',.061)
play('0001',10.85,15.76,38.1,'王秀',.070)

t=np.arange(N)/F
for side in [-1,1]:
 air=noise(t,90,740)*.0028+noise(t,31,101)*.005
 air*=.45+.42*fade(t,5.9,7.8)+.54*fade(t,11.6,14)
 air*=1-.68*fade(t,38,39.6)
 lay(room,0,air*ramp(t,dur,.4,1.5),side*.74)
a=span(0,7.3);lay(room,0,(noise(a,1350,6500)*.0034+noise(a,90,240)*(.004+.003*wave(a,3.48)))*ramp(a,7.3,.1,.35))
def tick(start,d,l,h,v,p=0):
 t=span(0,d);x=noise(t,l,h)*v*ramp(t,d,.002,.011)*np.exp(-4*t/d);lay(room,start,x,p)
def thump(at,v,f):
 t=span(0,1.25);x=(wave(t,f+29*np.exp(-t*11))+.34*wave(t,2*f))*np.exp(-t*6.8)*fade(t,0,.011);lay(room,at,v*x)
def pressure(at,d,v,lo=40,hi=460,pan=0):
 t=span(0,d);lay(room,at,v*noise(t,lo,hi)*np.sin(np.pi*t/d)**2,pan)
for a in [.08,.19,7.05,7.18,8.11,8.55,11.82,14.14,25.99,29.09,33.79,36.14]:
 tick(a,.18,950,6100,.019);tick(a+.017,.21,230,760,.018)
for k in range(18):tick(.4+k*.37,.04,1154,7129,.004,-.35)
for a in [7.41,8.36,9.3,10.2,11.03,31.2,32.2,33.31,34.51,37,38.06,41.97,43.08]:
 thump(a,.071,61);thump(a+.17,.038,73)
for a,d,v in [(6.92,.62,.011),(7.96,.99,.008),(10.38,.5,.009),(18.63,.55,.001),(30.1,.59,.005),(35.46,1,.006),(36.25,.33,.009)]:pressure(a,d,v,420,2020)
for at,d,v in [(5.96,1.44,.027),(11.38,3.04,.033),(13.4,2,.014),(21.89,1.8,.022),(25.28,3.9,.027),(28.16,1.32,.047),(33.09,2.87,.033),(36.17,1.86,.015),(43.22,1.5,.009)]:
 pressure(at,d,v,32,170)
 pressure(at+.12,d,.26*v,260,1140,.67)
 thump(at+.59*d,.094,42)
for at in [11.84,14.18,23.34,26.16,29.11,33.82,36.18]:
 a=span(0,1.43);lay(room,at,(wave(a,1175)*.012+wave(a,2363)*.003)*np.exp(-a*5)*fade(a,0,.006),-.4)
for i in range(19):
 at=33.4+2.1*(i/19)**.54
 tick(at,.093,1280,5100,.007,rng.uniform(-.94,.94))
a=span(0,6.4);lay(room,22.44,(wave(a,42+2*a)+noise(a,45,105))*.009*ramp(a,6.4,1,.39))
mix=(room+words)*ramp(t,dur,.04,1.4)[:,None]
gain=np.minimum(1.52,.77/np.maximum(ndi.maximum_filter1d(abs(mix).max(axis=1),1601),.01))
gain=ndi.uniform_filter1d(gain,801)

subs=[[.62,2.95,'那时候我哪晓得'],[2.95,5.78,'八十九了还这么好玩'],[9.48,11.55,'她踢我了'],[17.78,19.06,'梁工'],[19.16,21.86,'四十一号不是赢了吗？'],[22.84,24.71,'赢的是图纸'],[24.92,26.11,'王秀'],[27.05,28.61,'第一艘船啊'],[29.07,30.37,'还没造呢'],[30.78,33.18,'那……船上的人呢？'],[38.51,41.51,'另外那九千九百九十九艘船上'],[41.84,43.53,'我也生了她吗？']]
# The last 46 seconds keep the proof's exact audio and keyframes.
tail=mix*gain[:,None]
lip=ndi.gaussian_filter1d(np.minimum(1,np.sqrt(np.mean(woman.reshape(-1,2000)**2,1))*8),.48)
last=subs;subs=[];lines=[];start=74
front=F*start;N=120*F
t=np.arange(front)/F
words=np.zeros((N,2));room=np.zeros_like(words)
def cue(role,file,a,b,at,text,level=.098,band=False):
 sr,x=wavfile.read('dry/'+file+'.wav');assert sr==24000 and b<=len(x)/sr+.00001
 i=round(at*24);u=x[round(a*sr):round(b*sr)]/32768
 x=sig.resample_poly(u,2,1);v=np.arange(len(x))/F
 x=norm(fx(x,190 if band else 80,4900 if band else 12500))*level
 if band:x=np.tanh(2.6*x)*.44
 x*=ramp(v,len(x)/F,.009,.022)
 lay(words,i/24,x,-.07 if role=='老伴' else 0)
 for j,delay in enumerate([.039,.071,.092,.141,.186,.26]):
  lay(words,i/24+delay,x*.063*np.exp(-j*.38),(-1)**j*.67)
 end=i+int(np.ceil(len(x)/2000))
 lines.append(dict(role=role,take=file,startFrame=i,endFrame=end,startSample=2000*i,samples=len(x),sourceIn=a,sourceOut=b))
 subs.append([i,end+3,text])
def z(a,b,t,s):cue('周青','qing',a,b,t,s)
def w(a,b,t,s):cue('王秀','letter-ok',a,b,t,s,.092)
z(0,1.99,.21,'两百年了')
z(3.41,6.19,2.25,'地球头一回给我们写信')
w(0,1.84,5.37,'王荔后来过得好吗？')
z(7.71,9.18,7.64,'可王荔')
z(9.54,11.98,9.18,'已经去世一百零七年了')
z(14.38,17.05,11.83,'名单是昨晚寄的')
z(17.77,19.64,14.58,'才过了九个小时')
z(21,23.1,18.83,'从这儿到地球')
z(23.83,25.66,21.17,'光都得走十六年')
z(27.52,30.37,23.42,'图纸　建城手册')
z(30.73,32.45,26.37,'还有出生名册')
z(33.63,36.57,28.46,'船上出生的两百三十七万人')
z(37.38,39.48,31.58,'王荔排第一')
z(40.92,44.32,33.82,'她妈妈王秀还附了一封信')
w(2.49,3.37,37.55,'你们说')
w(3.99,6.08,38.65,'我替女儿投了赞成票')
w(6.08,9.17,40.75,'同意试航结束就关闭本船')
w(10.16,11.77,44.27,'可我签字那天')
w(12.38,14.36,46.04,'只是去育婴室接她')
w(15.5,16.8,48.43,'我该怎么签')
w(16.84,19.03,49.82,'才能只把孩子领回来？')
z(46.64,49.11,52.35,'我查得到她哪年结婚')
z(49.67,51.12,54.9,'哪年退休')
z(53.27,54.82,56.52,'可她过得好不好')
z(55.72,57.28,58.48,'哪一栏也没写')
z(64.91,66.62,60.32,'有一段采访')
cue('老伴','old',0,3.22,62.22,'花生糖呢？藏哪儿了？',.099,True)
cue('王荔','take-40',0,2.8,65.64,'在你屁股底下呀',.090,True)
cue('老伴','old',3.22,8.96,68.65,'你年轻那会儿',.10,True)
subs[-1][1]=round(70.94*24);subs.append([round(70.94*24),round(74.38*24),'不是说活到七十就够了吗？'])
for role,file,a,b,at,end in cuts:
 i=round((at+74)*F);n=round((end-at)*F)
 lines.append(dict(role=role,take=file,startFrame=i//2000,endFrame=int(np.ceil((i+n)/2000)),startSample=i,samples=n,sourceIn=a,sourceOut=b))
for a,b,s in last:subs.append([round((a+74)*24),round((b+74)*24),s])
for j in range(len(subs)-1):subs[j][1]=min(subs[j+1][0],subs[j][1])
for role in [1,-1]:
 air=noise(t,80,670)*.0032+noise(t,1300,3550)*.00085
 air+=noise(t,32,190)*(.005*(1-fade(t,4,6))+.008*(fade(t,11,15)-fade(t,22,24)))
 air*=1-.98*(fade(t,16.39,16.58)-fade(t,18.39,18.65))
 air+=.0029*noise(t,930,5900)*fade(t,60,62)
 lay(room,0,air*ramp(t,74,.3,.18),role*.77)
for a in [4.85,7.32,11.48,23.23,25.05,26.23,28.06,31.24,34.79,37.22,44.04,52.15,59.99,65.52,68.41,71.44,73.42]:
 pressure(a,.25+.12*np.sin(a),.0034,290,2600,-.32)
for a in [11.62,12.62,13.62,14.62,15.62,18.5,19.5,38.14,39.04,41.15,53.01,54.99,57.92,60.09,60.21,62.09,68.65,73.84]:
 tick(a,.164,590,4280,.042);tick(a+.014,.19,190,580,.028)
for a in [4.92,16.39,18.52,43.75,60.12,73.78]:
 thump(a,.064,48)
 q=span(0,1.3);lay(room,a,(wave(q,1175)*.013+wave(q,2363)*.003)*np.exp(-q*5)*fade(q,0,.006),-.4)
for a in [16.98,17.82]:pressure(a,.29,.003,520,3500,.2)
for a in [18.41,21.93,27.84,42.23,58.57,72.46]:pressure(a,1.52,.014,37,185)
for j in range(30):tick(62.2+j*.39,.045,1020,5500,.005,-.36)
master=words+room;master[front:]+=tail
gain=np.minimum(1,.755/np.maximum(ndi.maximum_filter1d(abs(master).max(axis=1),2001),.01))
master*=ndi.uniform_filter1d(gain,801)[:,None]
write('public/audio/master.wav',master)
def tm(f):
 m=round(f*1000/24);return '00:%02d:%02d,%03d'%(m//60000,m//1000%60,m%1000)
srt='\n'.join(f'{i+1}\n{tm(a)} --> {tm(b)}\n{s}\n' for i,(a,b,s) in enumerate(subs))
for d in ['小红书','B站']:open('../'+d+'/captions.srt','w').write(srt)
put('timeline.json',dict(fps=24,totalFrames=2880,sampleRate=F,lines=lines,subtitles=subs,lip=lip.round(3).tolist()))
print(len(subs),len(master))
