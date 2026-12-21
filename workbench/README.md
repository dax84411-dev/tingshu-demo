# 🎧 听书工作台 · PDF → 有声书（开源版）

![工作台界面](screenshot_result.png)

把一份 PDF 丢进去，等几十分钟……不对，几分钟，出来一段能戴耳机听的有声书。
**本地解析 · 0 成本（语音走微软 Edge 的免费接口 edge-tts）· 不需要 GPU**

## 它能干什么

- **丢进去**：一份带文字层的 PDF（论文、行业报告、课件都行）
- **出来**：一个 mp3（页面里可直接播放，同时落在 `out/` 目录）
- **可选音色**：晓晓（女）/ 云希（男）/ 晓伊（女）/ 云健（男）
- **上限**：默认前 50000 字（改 `core.py` 里的 `MAX_CHARS` 可放大）

## 什么样的电脑能跑

| 项目 | 要求 |
|---|---|
| 系统 | Windows 10 / 11（一键脚本）、macOS、Linux |
| Python | 3.9 或更高（实测 3.13） |
| 内存 | 4GB 及以上 |
| 显卡 | **不需要** —— 无独显 / 核显也行，纯 CPU 就能跑 |
| 硬盘 | 约 200MB（依赖 + 输出音频） |
| 网络 | 合成时需要联网（微软免费语音接口，无需注册、无需 key） |
| 安装 | 有 Python 就行，`start.bat` 会自动建虚拟环境、装依赖（清华镜像） |

## 三步跑起来（Windows）

1. 装 Python：python.org 下载安装，安装时勾 **Add python.exe to PATH**
2. 双击 **`start.bat`**（首次会自动建 `.venv` + 装依赖）
3. 浏览器打开 **http://127.0.0.1:7880** → 拖入 PDF → 点「🎧 一键生成语音」

## 命令行也行

```
pip install -r requirements.txt
python convert.py 你的文件.pdf
# → out/你的文件.mp3

python convert.py 你的文件.pdf --voice zh-CN-YunxiNeural --max-chars 50000
```

## 界面怎么用

1. 把 PDF 拖到「① 拖入 PDF 文件」
2. 选音色（默认晓晓）
3. 点「🎧 一键生成语音」
4. 等它跑完 → 页面下方「生成的有声书」可以直接播放；mp3 也保存到了 `out/`

## 常见问题

- **扫描版 PDF 能读吗？** 不能——pypdf 只能读带文字层的 PDF，扫描件要先做 OCR。
- **断网能用吗？** 解析文字全在本地；合成那一步要联网（调微软的免费语音接口）。
- **隐私？** PDF 解析、清洗都在你本机；合成时文本会发给微软的语音接口（edge-tts），敏感文档慎用。
- **一次最多多长？** 默认 50000 字（约 1 小时音频）上限；改 `core.py` 的 `MAX_CHARS` 可放大。
- **跑得慢？** 时间主要花在合成上（接口速度）；5 万字大约几分钟。
- **依赖装不上？** `start.bat` 已经用清华镜像；也可手动：`pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple`

## 文件结构

```
app.py           网页版（Gradio，端口 7880）
convert.py       命令行版
core.py          PDF 提取 / 文本清洗 / edge-tts 合成
requirements.txt 依赖（edge-tts, pypdf, gradio）
start.bat        Windows 一键启动
```

## License

MIT