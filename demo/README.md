# 听书试听机 · 开源 Demo

> 把文档，听成声音。

一个纯静态的**试听 Demo**：展示「本地解析 → 微软免费语音接口 → 句级字幕对齐」这条链路做出来的实际听感。

## 它是什么 / 不是什么

- ✅ **是什么**：一个「试听机」——点开就能听 3 段预先合成好的样片，字幕逐句高亮，点任意一句可以跳过去听。
- ❌ **不是什么**：不是在线 PDF 转换器。纯静态网页没有后端、不联网，也不会读取或上传你的文件。

完整工作台是本地跑的（文档本地解析 → 切句 → 调用语音接口逐段合成 → 播放）；本 Demo 展示的是「听起来是什么效果」。

## 30 秒跑起来

直接双击 `index.html`（Chrome / Edge / Safari 都行）；或者：

```
python -m http.server 8791
```

然后打开 <http://127.0.0.1:8791/>

## 目录

| 文件 | 说明 |
|---|---|
| `index.html` | 页面结构 |
| `style.css` | 样式 |
| `app.js` | 播放器逻辑（播放/暂停、进度条、逐句高亮、点句跳转、空格键） |
| `data.js` | 由 `gen_tts.py` 生成的音频索引 + 句级时间轴 |
| `audio/*.mp3` | 由 `gen_tts.py` 生成的三段示例音频 |
| `gen_tts.py` | 用 edge-tts 重新生成 `audio/` 与 `data.js` |

## 想换成自己的内容？

1. 打开 `gen_tts.py`，改 `SAMPLES` 里的 `title` / `text`
2. `pip install -r requirements.txt`
3. `python gen_tts.py`
4. 刷新页面即可（前端不用改）

## 技术链

```
SAMPLES(text) ──edge-tts(zh-CN-XiaoxiaoNeural)──▶ mp3 + SentenceBoundary(offset/duration)
                                                      │
                                                      ▼
                                                 data.js ──▶ 纯静态播放器
```

- 合成音频时需要联网；**播放阶段完全离线**
- 声音来自微软 Edge 的免费语音接口（edge-tts），本 Demo 不产生任何付费调用

## 隐私 / 数据

无统计脚本、无外链请求、无 Cookie、无后端。浏览器只加载本目录里的文件。

## License

MIT