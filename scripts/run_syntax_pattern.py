#!/usr/bin/env python3
"""本地试跑：句法模式重复度（syntax_pattern）。"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.metrics.syntax_pattern import analyze_syntax_pattern  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description="分析文本句法模式重复度")
    parser.add_argument(
        "input",
        nargs="?",
        default=str(ROOT / "examples" / "sample_zh.txt"),
        help="待分析文本文件路径",
    )
    parser.add_argument("--pretty", action="store_true", help="缩进输出 JSON")
    args = parser.parse_args()

    text = Path(args.input).read_text(encoding="utf-8")
    result = analyze_syntax_pattern(text)
    indent = 2 if args.pretty else None
    print(json.dumps(result, ensure_ascii=False, indent=indent))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
