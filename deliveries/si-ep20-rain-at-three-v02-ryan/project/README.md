# EP20 《凌晨三点的雨》第二版 · Ryan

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

使用 mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-8bit，版本 41d3337e8b7f2843a75841595fc14e4b9a7a4b96。原模型为 Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice。音色 ryan，台词和普通话指令只在本地处理。未克隆声音，无云端 TTS。权重另存，不进入工程或 Release。

在隔离环境安装 requirements-mlx.txt 所列版本，另备 FFmpeg。MODEL_DIR 指向已下载的模型根目录。scripts/voice.py 通过只含模型文件的临时链接目录隔离 ExFAT 的 AppleDouble 边车文件，不改模型。以下命令复用并检查缓存。变更台词时在副本中使用新的 PREFIX，保留原音频，再更新选段及镜头。

```sh
python scripts/voice.py ryan 0 1 3 4 7 8 9 10 11 12 13 14 15 16 18 19 20 21 22
PREFIX=take2- SEED=481 python scripts/voice.py ryan 2 5 6 17
python scripts/sound.py
```

本版使用首版画面码流直接封装。picture-timeline.json 提供烧录字幕原时码。edit.json 按从零开始的编号记录每句的选段、起点和删去的停顿区间。第 21 段删去开头额外的笑声。未变速或变调。voice-dry.wav 为处理后的单声道人声，public/audio/master.wav 为 48 kHz 双声道母带。原始 24 kHz 干声和参数在 audio 下。第一遍及补录均仅保留入选文件。

可将上面封装命令的 fresh-cut.mp4 换成首版正片并沿用 -map 参数，保留原画面且只使用新母带。若自行重新渲染画面，须再次复核成片和字幕。
