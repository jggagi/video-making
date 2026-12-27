# EP20 制作工程

本集使用 macOS 的 Core Graphics、Core Text、Metal 和 AVFoundation，独立于早期 Remotion 工程。需要 Apple 芯片、Xcode 命令行工具、苹方、宋体、DIN Alternate、Menlo 和 FFmpeg。运行目录为此 project。工作站先核验卷并通过 agent-dev run 执行构建和渲染。正式重导出另建版本，勿覆盖历史交付。

## 复现画面

时间轴、23 段离线配音、封面源、最终 PCM 均随工程保存。复用现有母带即可渲染，不必下载模型。

```sh
sh build.sh ./rain
./rain fresh-cover.png 121 0 2160 cover
./rain fresh-cut.mp4 0 7200 2160
ffmpeg -n -i fresh-cut.mp4 -i public/audio/master.wav -map 0:v -map 1:a -c:v copy -c:a aac -ar 48000 -b:a 256k -movflags +faststart fresh-film.mp4
```

参数依次是新文件名、首帧、帧数和宽度，帧数为 0 表示静帧。封面专门重排父女和标题，源场景时间为第 121 帧，非成片截帧。静态绘图在 artwork.h，运动和镜头在 scenes.h，水面扭曲、雨丝与颗粒在 rain.metal。使用 timeline.json 中的字幕起止帧，结束帧不含在内。切镜见 brief.md。

## 本机语音

使用 mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit，版本 41d3337e8b7f2843a75841595fc14e4b9a7a4b96。原模型为 Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice。音色 uncle_fu，台词和普通话指令只在本地处理。未克隆声音，无云端 TTS。权重另存，不进入工程或 Release。

在隔离环境安装 requirements-mlx.txt 所列版本，另备 FFmpeg。MODEL_DIR 指向已下载的模型根目录。scripts/voice.py 通过只含模型文件的临时链接目录隔离 ExFAT 的 AppleDouble 边车文件，不改模型。以下命令复用并检查缓存。变更台词时在副本中使用新的 PREFIX，保留原音频，再更新选段及镜头。

```sh
python scripts/voice.py uncle_fu
PREFIX=take2- SEED=340 python scripts/voice.py uncle_fu 7 8 10 18 20
python scripts/sound.py
```

每段 24 kHz 单声道，文件名及同名 JSON 对应文本、版本、种子、参数和散列。voiceplan.json 是预排时刻，sound.py 使用实际时长另定起点。重混前保留旧母带。sound.py 的输出为 48 kHz 双声道、每声道 5,760,000 样本，另写 captions.srt 和 timeline.json。标点分句后以局部低能量点对齐，未做逐字对齐。重导出后须重新测量、审阅并绑定文件散列。人工听看和手机端检查单独记录。
