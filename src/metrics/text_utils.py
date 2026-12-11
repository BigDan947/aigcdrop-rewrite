"""轻量文本切分工具（仅标准库，便于本地试跑）。"""

from __future__ import annotations

import re
from typing import List

_SENT_SPLIT = re.compile(r"(?<=[。！？；.!?;])\s*")
_TOKEN = re.compile(r"[\u4e00-\u9fff]|[A-Za-z0-9_]+")
_FUNC_WORDS = {
    "的",
    "了",
    "在",
    "是",
    "和",
    "与",
    "及",
    "对",
    "为",
    "由",
    "把",
    "被",
    "从",
    "到",
    "而",
    "且",
    "或",
    "并",
    "等",
    "其",
    "这",
    "那",
    "也",
    "就",
    "都",
    "很",
    "更",
    "还",
    "又",
    "不",
    "未",
    "无",
    "有",
    "之",
    "以",
    "于",
    "中",
    "上",
    "下",
    "通过",
    "进行",
    "实现",
    "基于",
    "关于",
    "对于",
    "随着",
    "因此",
    "从而",
    "此外",
    "同时",
    "首先",
    "其次",
    "最后",
    "综上所述",
}


def split_sentences(text: str) -> List[str]:
    parts = [p.strip() for p in _SENT_SPLIT.split(text.strip()) if p.strip()]
    return parts or ([text.strip()] if text.strip() else [])


def tokenize(text: str) -> List[str]:
    return _TOKEN.findall(text)


def skeletonize(text: str) -> str:
    """功能词保留、实词折叠为 X，得到粗粒度句法骨架。"""
    tokens = tokenize(text)
    if not tokens:
        return ""
    pieces: List[str] = []
    for tok in tokens:
        if tok in _FUNC_WORDS:
            pieces.append(tok)
        elif re.fullmatch(r"[\u4e00-\u9fff]", tok):
            pieces.append("X")
        elif re.fullmatch(r"[A-Za-z0-9_]+", tok):
            pieces.append("W")
        else:
            pieces.append(tok)
    return "".join(pieces)
