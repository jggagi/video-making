import numpy as np, wave, json,subprocess,sys,hashlib
from pathlib import Path
from scipy import signal
film=Path(sys.argv[1]);root=film.parent.parent
def cmd(args):return subprocess.run(args,check=True,capture_output=True)
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
master=root/'project/public/audio/master.wav'
with wave.open(str(master)) as w:
 assert w.getframerate()==48000 and w.getnframes()==5760000 and w.getnchannels()==2
 a=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float).reshape(-1,2).mean(axis=1)/32768
x=np.frombuffer(cmd(['ffmpeg','-v','error','-i',str(film),'-vn','-ac','1','-ar','48000','-f','f32le','-']).stdout,'<f4')
r=cmd(['ffmpeg','-hide_banner','-nostats','-i',str(film),'-vn','-af','loudnorm=I=-16:TP=-1.8:LRA=9:print_format=json','-f','null','-']).stderr.decode()
stats=json.loads(r[r.rfind('{'):r.rfind('}')+1]); sync=[]
for sec in [1,56,115]:
 pos=sec*48000; ref=a[pos:pos+96000]; part=x[pos-2400:pos+96000+2400]
 offset=int(np.argmax(signal.correlate(part,ref,mode='valid')))-2400
 sync.append([sec,offset,round(float(np.corrcoef(ref,x[pos+offset:pos+offset+len(ref)])[0,1]),6)])
report=dict(master=h(master),aac_decode_samples_per_channel=len(x),encoded_integrated_LUFS=stats['input_i'],encoded_true_peak_dBTP=stats['input_tp'],sync_seconds_lag_samples_correlation=sync)
print(report)
assert float(stats['input_tp'])<=-1 and all(abs(i[1])<128 and i[2]>.97 for i in sync)
(root/'review/encoded-audio-qa.json').write_text(json.dumps(report,indent=2)+'\n')
