# 🎧 听书工作台 · PDF → 有声书（开源版）

把一份 PDF 丢进去，几分钟，出来一段能戴耳机听的有声书。
**本地解析 · 0 成本（微软 Edge 免费语音接口 edge-tts）· 不需要 GPU**

![听书工作台界面](workbench/screenshot_result.png)

> 之前发过的「听书试听机」小样片在 [`demo/`](demo/)；**真正能用的工作台在 [`workbench/`](workbench/)**。

## 它能干什么

| | |
|---|---|
| 丢进去 | 一份带文字层的 PDF（论文 / 行业报告 / 课件…） |
| 出来 | 一个 mp3（网页里直接播放，也存到 `workbench/out/`） |
| 音色 | 晓晓（女）/ 云希（男）/ 晓伊（女）/ 云健（男） |
| 上限 | 默认 50000 字（改 `core.py` 的 `MAX_CHARS` 可放大） |

## 什么样的电脑能跑

| 项目 | 要求 |
|---|---|
| 系统 | Windows 10 / 11（一键脚本）/ macOS / Linux |
| Python | 3.9 或更高（实测 3.13） |
| 内存 | 4GB 及以上 |
| 显卡 | **不需要** —— 无独显 / 核显也行（纯 CPU） |
| 硬盘 | 约 200MB（依赖 + 输出） |
| 网络 | 合成时需要（微软免费接口 edge-tts，无需注册、无需 key） |

## 三步跑起来（Windows）

1. 装 Python：python.org 下载安装，勾 **Add python.exe to PATH**
2. 双击 **`workbench/start.bat`**（首次会自动建 `.venv`、装依赖、起网页）
3. 浏览器打开 **http://127.0.0.1:7880** → 拖入 PDF → 点「🎧 一键生成语音」

命令行也行：

```
cd workbench
pip install -r requirements.txt
python convert.py 你的文件.pdf
# → out/你的文件.mp3
```

详细说明见 [`workbench/README.md`](workbench/README.md)。

## 常见问题（速览）

- **扫描版 PDF？** 读不了——没有文字层，要先 OCR
- **断网？** 文字解析全在本地；合成那步要联网
- **隐私？** 解析在本地；合成时文本会发给微软语音接口（edge-tts）
- **多长？** 默认 50000 字上限

## 目录

```
workbench/   真正能用的工作台（app.py 网页 / convert.py 命令行 / core.py 核心 / start.bat 一键启动）
demo/        听书试听机（纯静态试听页 + gen_tts.py，演示用）
```

## License

MIT