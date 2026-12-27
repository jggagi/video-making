"""Offline Qwen3-TTS. Run from project with MODEL_DIR set to a local MLX snapshot."""
import os, json, hashlib, time, sys
from pathlib import Path
os.environ.update(HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1", HF_HUB_DISABLE_TELEMETRY="1", TOKENIZERS_PARALLELISM="false")
import numpy as np
import soundfile as sf
import mlx.core as mx
from mlx_audio.tts.utils import load_model
model_dir=Path(os.environ['MODEL_DIR']).resolve(strict=True)
plan=json.loads(Path('voiceplan.json').read_text())
A=Path('audio')
A.mkdir(exist_ok=True)
# ExFAT may expose AppleDouble sidecars to MLX's *.safetensors glob.
# Give the loader a transient view of the public model files only.
import tempfile
view=tempfile.TemporaryDirectory(prefix='qwen-model-view-')
for item in model_dir.rglob('*'):
 if item.is_file() and not item.name.startswith('.') and item.suffix in ('.json','.txt','.safetensors'):
  link=Path(view.name)/item.relative_to(model_dir)
  link.parent.mkdir(exist_ok=True,parents=True)
  link.symlink_to(item)
model=load_model(view.name)
print('loaded',model.config.tts_model_type,model.config.tts_model_size,model.get_supported_speakers(),flush=True)
assert model.config.tts_model_type=='custom_voice' and model.config.tts_model_size=='1b7'
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def render(n,voice,seed,prefix):
 text=plan[n][1]
 p=A/f'{prefix}{n:02}.wav'
 log=p.with_suffix('.json')
 cfg=dict(model='mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit',revision='41d3337e8b7f2843a75841595fc14e4b9a7a4b96',voice=voice,seed=seed,temperature=0.58,language='chinese',text=text,instruct='你是三十五岁的年轻爸爸，用标准普通话和朋友讲昨天带女儿出去玩的事。清亮温暖的青年男声，语气亲切，偶尔带一点笑意。中等语速，发音松弛，轻声说话，停顿自然，像聊天一样。')
 if p.exists():
  old=json.loads(log.read_text())
  assert old['sha256']==sha(p) and old['settings']==cfg
  print('verified',n);return
 mx.random.seed(seed)
 start=time.time()
 chunks=list(model.generate_custom_voice(text=text,speaker=voice,language='chinese',instruct=cfg['instruct'],temperature=cfg['temperature'],max_tokens=220))
 x=np.concatenate([np.asarray(r.audio).reshape(-1) for r in chunks])
 sr=chunks[0].sample_rate
 assert np.all(np.isfinite(x)) and x.size>sr/3 and np.max(np.abs(x))>0.015
 x=x*(0.86/max(abs(x)))
 sf.write(p,x,sr,subtype='PCM_16')
 info=dict(settings=cfg,sha256=sha(p),samples=len(x),sample_rate=sr,duration=len(x)/sr,elapsed=time.time()-start)
 log.write_text(json.dumps(info,ensure_ascii=False,indent=2)+'\n')
 print(p,round(len(x)/sr,3),round(time.time()-start,1),'s',text,flush=True)
 mx.clear_cache()
if sys.argv[1:]==['trial']:
 for i in [0,8,22]:
  for v in ['dylan','aiden','ryan','eric']: render(i,v,208+i,v+'-')
else:
 voice=sys.argv[1]
 for i in (map(int,sys.argv[2:]) if len(sys.argv)>2 else range(len(plan))):
  render(i,voice,int(os.environ.get('SEED',208))+i,os.environ.get('PREFIX',voice+'-'))
