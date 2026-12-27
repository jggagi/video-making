"""Mix offline narration with a procedural rain soundscape. No music or remote dependencies."""
from pathlib import Path
import hashlib,json,subprocess,math,wave,re
import numpy as np
from scipy import signal
from scipy.io import wavfile
A=Path('audio')
plan=json.loads(Path('voiceplan.json').read_text())
start=[.12,4.7,13.5,20.7,26.1,32.1,38,41.8,46.3,54.5,61.5,66.3,72.2,77.2,82.6,87.9,92,98,103.6,107.25,110.2,112.65,116]
R=48000;N=120*R
narr=np.zeros(N);timings=[];captions=[];nt=active=0
def srt(f):
 ms=round(f*1000/60)
 return f'00:{ms//60000:02}:{ms//1000%60:02},{ms%1000:03}'
def chunks(text):
 parts=re.findall('[^，。？！]+[，。？！]?',text);out=[]
 for p in parts:
  if out and not out[-1].endswith('。') and len(out[-1]+p)<=13 and (len(out[-1])<=6 or len(p)<=5):out[-1]+=p
  else:out.append(p)
 return out
for i,(_,text) in enumerate(plan):
 p=A/(('take2-' if i in [7,8,10,18,20] else 's')+f'{i:02d}.wav')
 m=json.loads(p.with_suffix('.json').read_text())
 assert m['settings']['text']==text and m['sha256']==hashlib.sha256(p.read_bytes()).hexdigest()
 sr,x=wavfile.read(p);assert sr==24000
 x=signal.resample_poly(x.astype(float)/32768.,2,1)
 x=signal.sosfilt(signal.butter(2,68,fs=R,btype='highpass',output='sos'),x)
 env=np.sqrt(np.mean(x[:len(x)//480*480].reshape(-1,480)**2,axis=1))
 idx=np.where(env>max(env)*.033)[0]; active+=len(idx)*.01
 nt+=len(re.sub('[，。？！]','',text))
 a=max(0,idx[0]-5);b=min(len(env),idx[-1]+10)
 x=x[a*480:b*480];x*=.126/(np.sqrt(np.mean(env[idx]**2))+1e-10)
 x=np.tanh(x*1.05)
 x[:384]*=np.linspace(0,1,384);x[-480:]*=np.linspace(1,0,480)
 fr=round(start[i]*60);end=fr+math.ceil(len(x)/800)
 assert end<=round((start+[120])[i+1]*60), i
 narr[fr*800:fr*800+len(x)]=x
 timings.append(dict(id=i,source=str(p),startFrame=fr,endFrame=end,trimStartSamples=int(a*480),samples=len(x),text=text))
 lines=chunks(text); cuts=[fr];pos=0;energy=env[a:b]
 for j,line in enumerate(lines[:-1]):
  pos+=len(line);center=int(len(energy)*pos/len(text))
  l=max(int((cuts[-1]-fr+34)*100/60),center-48);r=min(len(energy)-40,center+48)
  split=center if r<=l else l+np.argmin(energy[l:r]/max(env)+.000038*(np.arange(l,r)-center)**2)
  cuts.append(fr+round(split*.6))
 cuts.append(min(round((start+[120])[i+1]*60)-5,end+14))
 for j,line in enumerate(lines):
  txt=line.rstrip('，。')
  assert 0<len(txt)<=15,(txt,i)
  captions.append(dict(startFrame=cuts[j],endFrame=cuts[j+1],text=txt))
 print(i,fr,end,'|'.join(lines))
assert all(c['endFrame']>c['startFrame'] for c in captions)
Path('captions.srt').write_text(''.join(f"{n+1}\n{srt(c['startFrame'])} --> {srt(c['endFrame'])}\n{c['text']}\n\n" for n,c in enumerate(captions)))
Path('timeline.json').write_text(json.dumps(dict(fps=60,frames=7200,beats=timings,captions=captions,spoken_characters=nt,active_seconds=round(active,2)),ensure_ascii=False,indent=2)+'\n')
rng=np.random.default_rng(730)
mix=np.zeros((N,2),dtype=np.float32)
def noise(n,f1,f2):
 x=signal.sosfilt(signal.butter(2,[f1,f2],'bandpass',fs=R,output='sos'),rng.normal(size=n))
 return x/np.std(x)
def event(t,x,pan=0):
 k=round(t*60)*800;end=min(k+len(x),N)
 if k>=end:return
 mix[k:end]+=np.outer(x[:end-k],np.sqrt([1-pan,1+pan])).astype(np.float32)
def drip(t,amp,pitch,pan=0):
 u=np.arange(round(.29*R))/R
 x=np.sin(2*np.pi*pitch*(u-.009*np.exp(-u/.01)))*np.exp(-u*29)
 x+=.18*np.sin(2*np.pi*pitch*1.7*u)*np.exp(-u*17)
 x[:48]*=np.linspace(0,1,48)
 event(t,amp*x,pan)
def rustle(t,amp,d,f1=820,f2=5800,pan=0):
 u=np.linspace(0,1,round(R*d));event(t,amp*noise(len(u),f1,f2)*(np.sin(u*np.pi)**1.45),pan)
t=np.arange(N)/R
for k in (0,1):
 for lo,hi,amount in [(90,440,.0035),(900,7200,.0020)]:
  mix[:,k]+=noise(N,lo,hi)*amount*(.8+.2*np.sin(t*1.13))
 env=np.interp(t,[0,1.5,4.8,6,11,13,15,24,25,66,69.7,71,73,75,88,92,101,104,107,114,115,120],[.8,.6,.4,0,0,.37,.2,.14,0,0,0,.32,1,.65,.94,.8,.8,.38,.13,.05,0,0])
 mix[:,k]+=env*(.013*noise(N,350,8000)+.013*noise(N,65,430))*(.92+.13*np.sin(t*2.3+k))
for t0 in [0.45,1.7,2.84,4.15,40.1,40.37,40.69,44.4,67.95,69.25,70.13,70.44,70.78,71.07,71.3,71.51,71.66,71.8,119.35]:
 drip(t0,.082 if t0 in [67.95,69.25,119.35] else .044,rng.uniform(440,1300),rng.uniform(-.65,.65))
for i in range(250):
 drip(rng.uniform(71.9,104.9),rng.uniform(.005,.021),rng.uniform(330,2100),rng.uniform(-.9,.9))
for i in range(14):
 rustle(82.65+.335*i,.037,.19,460,4100,.45*math.sin(i))
for t0 in [26,27.3,29.1,30,46.1,54.6,58,104,110.74,114.9]:
 rustle(t0,.016,.17)
for t0 in [16.5,40,73.1]:rustle(t0,.012,1.78,96,1000)
for i in range(13):
 rustle(55.55+i,.05,.024,1100,4950)
for t0 in [59.74,60.12]:
 u=np.arange(R)/R
 event(t0,.024*np.sin(2*np.pi*1300*u)*np.exp(-u*8)*np.minimum(1,u*160))
mix+=narr[:,None]
mix*=np.interp(t,[0,.09,119.48,120],[0,1,1,0])[:,None]
dest=Path('public/audio');dest.mkdir(exist_ok=True,parents=True)
wavfile.write(dest/'mix-float.wav',R,mix)
# Two-pass loudness normalization with true peak limiting at oversampled rate.
par='loudnorm=I=-16:TP=-1.8:LRA=9:print_format=json'
run=['ffmpeg','-v','info','-i',str(dest/'mix-float.wav'),'-af']
r=subprocess.run(run+[par,'-f','null','-'],capture_output=True,text=True,check=True)
m=json.loads(r.stderr[r.stderr.rfind('{'):r.stderr.rfind('}')+1])
filters=par+':measured_I='+m['input_i']+':measured_TP='+m['input_tp']+':measured_LRA='+m['input_lra']+':measured_thresh='+m['input_thresh']+':offset='+m['target_offset']+':linear=true,aresample=48000,atrim=end_sample=5760000'
r=subprocess.run(run+[filters,'-c:a','pcm_s16le','-y',str(dest/'master.wav')],capture_output=True,text=True,check=True)
rep=json.loads(r.stderr[r.stderr.rfind('{'):r.stderr.rfind('}')+1]);print(rep)
with wave.open(str(dest/'master.wav')) as w:assert w.getnframes()==N and w.getnchannels()==2
Path('mix.json').write_text(json.dumps(rep,indent=2)+'\n')
