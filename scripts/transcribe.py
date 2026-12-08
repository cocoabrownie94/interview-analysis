#!/usr/bin/env python3
"""本地面试录音转写脚本（mlx-whisper，Apple Silicon 加速，零 token 消耗）。

用法:
    transcribe.py <音频文件> [-o 输出.txt] [--model 模型名] [--language zh]

输出:
    带时间戳的逐段文字稿（写入文件），stdout 只打印统计信息和输出路径。
    注意：whisper 不做说话人分离，面试官/候选人需在分析阶段按内容推断。
"""
import argparse
import sys
import time
from pathlib import Path

DEFAULT_MODEL = "mlx-community/whisper-large-v3-turbo"


def main() -> int:
    parser = argparse.ArgumentParser(description="本地转写面试录音")
    parser.add_argument("audio", help="音频文件路径（m4a/mp3/wav 等）")
    parser.add_argument("-o", "--output", help="输出文本路径，默认与音频同目录同名 .txt")
    parser.add_argument("--model", default=DEFAULT_MODEL, help=f"模型名，默认 {DEFAULT_MODEL}")
    parser.add_argument("--language", default="zh", help="语言代码，默认 zh")
    args = parser.parse_args()

    audio_path = Path(args.audio).expanduser().resolve()
    if not audio_path.exists():
        print(f"ERROR: 文件不存在: {audio_path}", file=sys.stderr)
        return 1

    output_path = Path(args.output).expanduser().resolve() if args.output else audio_path.with_suffix(".txt")

    import mlx_whisper  # 延迟导入，参数错误时不必加载重库

    start = time.time()
    result = mlx_whisper.transcribe(
        str(audio_path),
        path_or_hf_repo=args.model,
        language=args.language,
        verbose=False,
        condition_on_previous_text=False,  # 减少长录音中的幻觉复读
    )
    elapsed = time.time() - start

    segments = result.get("segments", [])
    lines = []
    for seg in segments:
        m, s = divmod(int(seg["start"]), 60)
        h, m = divmod(m, 60)
        lines.append(f"[{h:02d}:{m:02d}:{s:02d}] {seg['text'].strip()}")
    text = "\n".join(lines)
    output_path.write_text(text, encoding="utf-8")

    total_chars = sum(len(seg["text"]) for seg in segments)
    print(f"OK | 耗时 {elapsed/60:.1f} 分钟 | {len(segments)} 段 | {total_chars} 字")
    print(f"OUTPUT: {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
