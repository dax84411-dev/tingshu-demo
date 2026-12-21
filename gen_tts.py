#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
听书试听机 · 开源 Demo —— 音频与字幕生成脚本

用 edge-tts（微软 Edge 的免费在线语音合成接口）把示例文案合成 mp3，
同时拿到句级时间轴（SentenceBoundary），写入 data.js 供网页播放器使用。

用法：
    pip install edge-tts
    python gen_tts.py

（合成音频时需要联网；网页播放阶段完全离线。）
"""
import asyncio
import json
import pathlib

import edge_tts

VOICE = "zh-CN-XiaoxiaoNeural"   # 晓晓 · 中文女声
RATE = "+0%"

SAMPLES = [
    {
        "id": "intro",
        "title": "开场 · 这是怎么来的",
        "text": "这是一台没有独立显卡的轻薄本，用本地脚本和微软的免费语音接口，"
                "把一篇长文档变成有声书之后，你会听到的声音。"
                "你现在听到的这句话，从文字到声音，一分钱没花。",
    },
    {
        "id": "how",
        "title": "三步 · 怎么做的",
        "text": "整个过程只有三步。第一步，把文档放进来，本地解析全文，按段落切成一句一句。"
                "第二步，把文字交给微软 Edge 的免费语音接口，逐段合成，选的是晓晓的音色。"
                "第三步，把音频和字幕对齐，装进一个网页，戴上耳机就能听。",
    },
    {
        "id": "honest",
        "title": "实话 · 它还不行的地方",
        "text": "当然它也不完美。表格会被读成一串数字，复杂排版偶尔断句奇怪。"
                "但拿来听概念、听结论、听行业综述，已经比盯着屏幕强太多了。",
    },
]

ROOT = pathlib.Path(__file__).resolve().parent
AUDIO_DIR = ROOT / "audio"


async def synth(sample):
    out = AUDIO_DIR / f"{sample['id']}.mp3"
    communicate = edge_tts.Communicate(
        sample["text"], VOICE, rate=RATE, boundary="SentenceBoundary"
    )
    sentences = []
    audio_bytes = 0
    with open(out, "wb") as f:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
                audio_bytes += len(chunk["data"])
            elif chunk["type"] == "SentenceBoundary":
                sentences.append(
                    {
                        "t": round(chunk["offset"] / 1e7, 3),
                        "d": round(chunk["duration"] / 1e7, 3),
                        "text": chunk["text"],
                    }
                )
    duration = round(max(s["t"] + s["d"] for s in sentences), 3) if sentences else 0.0
    print(f"[OK] {sample['id']}: {audio_bytes / 1024:.0f} KB, {duration:.1f}s, {len(sentences)} 句")
    return {
        "id": sample["id"],
        "title": sample["title"],
        "audio": f"audio/{sample['id']}.mp3",
        "duration": duration,
        "sentences": sentences,
    }


async def main():
    AUDIO_DIR.mkdir(exist_ok=True)
    samples = []
    for s in SAMPLES:
        samples.append(await synth(s))
    data = {"voice": VOICE, "samples": samples}
    js = "// 由 gen_tts.py 自动生成，请勿手动修改\nwindow.DEMO_DATA = " + json.dumps(
        data, ensure_ascii=False, indent=2
    ) + ";\n"
    (ROOT / "data.js").write_text(js, encoding="utf-8")
    print("[OK] data.js 已写入")


if __name__ == "__main__":
    asyncio.run(main())