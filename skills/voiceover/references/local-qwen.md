# video-making 本地旁白

使用 MLX Audio 和 `mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit`。新作沿用离线流程。台词、录音和转写留在本地。不要把模型加载失败当作允许云端调用的理由。其他项目按各自要求处理。

## 父亲角色

EP20 选定 Ryan（`ryan`）作为三十多岁父亲的声音，同类角色沿用。先听开场、转述女儿的提问和片尾三处。完整听查各段，注意多出的笑声、气声和过长的停顿。按需要重录或调整句间静音，保留自然音高。不同角色另选，保留历史配音。

## 先试一句

1. 在 Apple 芯片 Mac 上检查项目环境、挂载卷和可用空间，复用现有隔离环境和已校验权重。EP20 使用 Python 3.12、mlx-audio 0.6.13 和模型修订版 `41d3337e8b7f2843a75841595fc14e4b9a7a4b96`。需要补权重时仅取公开模型文件并校验，模型和本机配置留在仓库外。
2. 从仓库的 `deliveries/si-ep20-rain-at-three-v02-ryan/project` 取 `scripts/voice.py`、`requirements-mlx.txt` 与 `voiceplan.json` 格式。使用新作品的独立目录和台词，不能覆盖旧工程。每行记录计划起点秒数及发音文本。按角色调整脚本中的演绎指令，确保指令进入缓存键。
3. 将 `MODEL_DIR` 指向本地模型目录。用已准备的 Python 环境从新作品工程运行下列命令。加载器强制离线，通过临时链接排除 ExFAT 边车文件。Mac 工作站按本机约定调用构建包装器。

```sh
python scripts/voice.py ryan 0
python scripts/voice.py ryan
```

第一条只合成开场，听过重音、音色和停顿再批量执行第二条。换声音、种子或指令时用新的 PREFIX 保存候选。例如 `PREFIX=take2- SEED=340 python scripts/voice.py ryan 7` 只重录第八句。换模型修订版时同步修改脚本中的版本标记，重新校验实际权重。已缓存的音频须核对设置、文本和文件散列才可复用。

## 接入时间轴

逐段核验实际采样率、时长、缺字和异常停顿。根据选段的 PCM 时长重新安排字幕、转场和音效。EP20 的起点、录音选段和停顿保存在 edit.json 中，雨声与片长由 sound.py 控制，新作应另定。保留每段 WAV、参数、取舍和最终母带。检查编码后的峰值、响度、同步和尾句，真人外放验收单独记录。
