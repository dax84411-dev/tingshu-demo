#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
听书工作台 · 命令行入口

用法：
    python convert.py 你的文件.pdf
    python convert.py 你的文件.pdf -o out/我的书.mp3
    python convert.py 你的文件.pdf --voice zh-CN-YunxiNeural
    python convert.py 你的文件.pdf --max-chars 50000

默认输出到 ./out/<文件名>.mp3
（合成需要联网：调用微软 Edge 的免费语音接口，无需注册、无需 key）
"""
import argparse
import os
import sys
import time

from core import DEFAULT_VOICE, MAX_CHARS, VOICES, build_audio


def main():
    ap = argparse.ArgumentParser(description="听书工作台：把 PDF 变成有声书（mp3）")
    ap.add_argument("pdf", help="输入 PDF 文件路径")
    ap.add_argument("-o", "--out", default=None, help="输出 mp3 路径（默认 out/<文件名>.mp3）")
    ap.add_argument("--voice", default=DEFAULT_VOICE,
                    help="音色，默认 zh-CN-XiaoxiaoNeural（可选：" + "、".join(v for v, _ in VOICES) + "）")
    ap.add_argument("--max-chars", type=int, default=MAX_CHARS, help="最多合成多少个字，默认 50000")
    args = ap.parse_args()

    if not os.path.isfile(args.pdf):
        print("[错误] 找不到文件：" + args.pdf)
        return 1

    name = os.path.splitext(os.path.basename(args.pdf))[0]
    out = args.out or os.path.join("out", name + ".mp3")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)

    t0 = time.time()
    print(f"[1/2] 正在提取文本：{args.pdf}")
    try:
        info = build_audio(args.pdf, out, voice=args.voice, max_chars=args.max_chars)
    except ValueError as e:
        print("[错误] " + str(e))
        return 2
    except Exception as e:  # 网络/依赖问题
        print("[错误] 合成失败：" + str(e))
        print("        （合成需要联网：调用微软 Edge 的免费语音接口）")
        return 3

    print(f"      共 {info['pages']} 页，提取到 {info['total_chars']} 字，本次合成 {info['used_chars']} 字")
    print(f"[2/2] 合成完成 → {os.path.abspath(out)}  （{time.time() - t0:.1f}s）")
    return 0


if __name__ == "__main__":
    sys.exit(main())