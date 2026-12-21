# -*- coding: utf-8 -*-
"""
听书工作台 · 网页版（Gradio）

用法：
    python app.py
然后浏览器打开 http://127.0.0.1:7880
拖入 PDF → 点「一键生成语音」 → 出 mp3（可在线播放）
"""
import datetime
import os
import time

import gradio as gr

from core import DEFAULT_VOICE, MAX_CHARS, VOICES, clean_text, extract_text, synthesize

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(BASE_DIR, "out")
os.makedirs(OUT_DIR, exist_ok=True)


def _file_path(f):
    """兼容不同 gradio 版本：File 组件可能给 str，也可能给带 .name 的对象。"""
    if f is None:
        return None
    if isinstance(f, (list, tuple)):
        f = f[0] if len(f) else None
    if f is None:
        return None
    return f if isinstance(f, str) else getattr(f, "name", None)


def generate(pdf_file, voice, max_chars):
    path = _file_path(pdf_file)
    if not path:
        return "请先拖入一个 PDF 文件。", None, ""
    try:
        raw, pages = extract_text(path)
    except Exception as e:
        return f"❌ PDF 解析失败：{e}", None, ""
    clean = clean_text(raw)
    if not clean:
        return ("⚠️ 没有提取到文字——这可能是纯图片/扫描版 PDF（需要先 OCR）。", None, "")

    n = int(max_chars or MAX_CHARS)
    used = clean[:n]
    base = os.path.splitext(os.path.basename(path))[0]
    out_path = os.path.join(OUT_DIR, f"{base}_{datetime.datetime.now().strftime('%H%M%S')}.mp3")

    t0 = time.time()
    try:
        synthesize(used, out_path, voice=voice or DEFAULT_VOICE)
    except Exception as e:
        return (f"❌ 合成失败：{e}　（合成需要联网，调用微软 Edge 的免费语音接口）", None, "")

    msg = (f"✅ 完成：{pages} 页 / 共 {len(clean)} 字，本次合成前 {len(used)} 字（{time.time() - t0:.1f}s）\n"
           f"输出：{out_path}")
    preview = used[:600] + ("…" if len(used) > 600 else "")
    return msg, out_path, preview


with gr.Blocks(title="听书工作台 · PDF → 有声书") as demo:
    gr.Markdown(
        "# 🎧 听书工作台\n"
        "**丢一个 PDF 进来 → 得到一段能戴耳机听的有声书。**\n\n"
        "本地解析 · 微软免费语音接口（edge-tts）· 0 成本 · 不需要 GPU"
    )
    with gr.Row():
        with gr.Column(scale=1):
            pdf_in = gr.File(label="① 拖入 PDF 文件", file_types=[".pdf"], file_count="single")
            voice_in = gr.Dropdown(
                choices=[(label, v) for v, label in VOICES],
                value=DEFAULT_VOICE,
                label="② 音色",
            )
            max_in = gr.Number(value=MAX_CHARS, label="③ 最多合成字数（默认 5 万）", precision=0)
            btn = gr.Button("🎧 一键生成语音", variant="primary")
        with gr.Column(scale=2):
            status = gr.Textbox(label="状态", interactive=False)
            audio_out = gr.Audio(label="生成的有声书（可直接播放）", autoplay=True, interactive=False)
            text_out = gr.Textbox(label="文本预览（前 600 字）", lines=8)

    btn.click(generate, inputs=[pdf_in, voice_in, max_in], outputs=[status, audio_out, text_out])


if __name__ == "__main__":
    print("听书工作台启动中：http://127.0.0.1:7880")
    demo.queue().launch(server_port=7880, inbrowser=True)