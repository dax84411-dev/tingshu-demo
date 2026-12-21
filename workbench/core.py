# -*- coding: utf-8 -*-
"""听书工作台 · 核心：PDF 提取 → 文本清洗 → edge-tts 合成（免费、无需 key）"""
import asyncio
import re

import edge_tts
from pypdf import PdfReader

DEFAULT_VOICE = "zh-CN-XiaoxiaoNeural"
MAX_CHARS = 50000  # 单次合成字数上限（想更长就改这里）

VOICES = [
    ("zh-CN-XiaoxiaoNeural", "晓晓 · 女声（推荐）"),
    ("zh-CN-YunxiNeural", "云希 · 男声"),
    ("zh-CN-XiaoyiNeural", "晓伊 · 女声"),
    ("zh-CN-YunjianNeural", "云健 · 男声"),
]

# 常见网页/课件「导航垃圾词」，视你的 PDF 情况可增删
JUNK_WORDS = [
    "在线课程", "动手实验", "认证考试", "企业培训", "个人中心", "退出登录",
    "请输入感兴趣的课程关键词", "备案 控制台", "腾讯云培训认证",
]


def extract_text(pdf_path):
    """用 pypdf 把整本 PDF 的文本抽出来。返回 (text, 页数)。"""
    reader = PdfReader(pdf_path)
    total_pages = len(reader.pages)
    parts = []
    for page in reader.pages:
        t = page.extract_text() or ""
        if t.strip():
            parts.append(t)
    return "\n".join(parts), total_pages


def clean_text(text):
    """把提取出来的文字收拾干净：换行合并、去网址、去垃圾词、压空白。"""
    text = text.replace("\n", " ")
    text = re.sub(r"https?://\S+", "", text)
    for w in JUNK_WORDS:
        text = text.replace(w, "")
    text = re.sub(r"\d{4}/\d{1,2}/\d{1,2}", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


async def _synth(text, voice, rate, out_path):
    communicate = edge_tts.Communicate(text, voice, rate=rate)
    await communicate.save(out_path)


def synthesize(text, out_path, voice=DEFAULT_VOICE, rate="+0%"):
    """调微软 Edge 的免费语音接口，把文本合成 mp3。需要联网。"""
    asyncio.run(_synth(text, voice, rate, out_path))
    return out_path


def build_audio(pdf_path, out_path, voice=DEFAULT_VOICE, max_chars=MAX_CHARS, rate="+0%"):
    """一条龙：PDF → 文本 → 清洗 → 合成。返回 dict（pages/total_chars/used_chars/out_path）"""
    raw, pages = extract_text(pdf_path)
    clean = clean_text(raw)
    if not clean:
        raise ValueError("没有提取到文字——这可能是纯图片/扫描版 PDF（需要先 OCR）")
    used = clean[: int(max_chars)]
    synthesize(used, out_path, voice=voice, rate=rate)
    return {
        "pages": pages,
        "total_chars": len(clean),
        "used_chars": len(used),
        "out_path": out_path,
    }