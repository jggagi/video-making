# 《凌晨三点的雨》Ryan 版交付复核

该版本为第四季 EP20 的第二份正式成片。Q 在男声比较中选定 Ryan。第一版 Uncle_Fu 与 Dylan 选角样片均已保留，后者仅在本机。小红书账号无任何操作，交接包待本人手动使用。

## 声音处理

全片 23 段均为本地 Qwen3-TTS 1.7B CustomVoice 的 Ryan 音色。保留选角时的开场、女儿问话和末句录音，其余台词本地补录。按从 0 开始的编号，第 2、5、6、17 段选用第二次录音。第 21 段去掉不在台词内的笑声。剪短部分空白，未整体变速、变调。改动详见 [语音记录](revision.json)和[选段与停顿](../project/edit.json)。

完整听查了混音，并复听最终 MP4 的问话与片尾。女儿的话由父亲转述。保留雨声、纸船和脚步效果。无配乐、声音克隆或云端语音合成。试听选声和真人验收整片分别记录，后者和手机外放尚未完成。

## 画面与技术检查

- [成片验证](media-validation-20261227T103745.971224Z.json)通过完整解码和源文件扫描。120 秒，2160 × 3840，60 fps，7,200 帧。
- [逐帧检查](visual-qc-xiaohongshu/report.json)未发现疑似闪帧。视频码流 SHA-256 和 43 条字幕与初版一致。沿用首版已复核的 [前段](sheet-01.jpg)、[中段](sheet-02.jpg) 与 [后段](sheet-03.jpg) 抽帧，来源见 [帧号表](sample-frames.json)。
- [编码后测量](encoded-audio-qa.json)为 −16.03 LUFS、−1.59 dBTP。开头、中段和片尾三个采样位置相对于母带的时差均为零。字幕按句对齐，未作逐字转写。
- [本地成片副本](local-final-addition.json)已验散列。历史作品存在迁移软链接，本次用隔离目录建索引，核验原有 36 个版本与 65 份成片记录均未改变。

[11.5 秒混音试听](ryan-preview.wav)取自正片的 0–4 秒和 46–53.5 秒，片段间淡出与淡入。

## GitHub 归档

[作品 Release](https://github.com/jggagi/video-making/releases/tag/film-si-ep20-rain-at-three-v02-ryan-7175ffbb9489) 和 [成片备份](https://github.com/jggagi/video-making/releases/tag/final-si-ep20-rain-at-three-v02-ryan-7175ffbb9489) 各留存一份 Ryan 正片。[作品核验](github-film-verification.json)和[全库核验](../../../final/backup-verification.json)已比对本地文件、下载地址、大小与远端 SHA-256。共 37 个作品版本，66 份正式成片。

[独立恢复抽测](final-restore-probe.json)成功下载 Ryan 正片，再次执行时跳过了已验证文件。抽测目录已清理。
