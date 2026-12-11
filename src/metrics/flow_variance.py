"""语流起伏度（原「语流突发度」演示实现）。

思路参考 GPTZero 类 dispersion 信号：
- 句长变异系数过低 → 节奏过于整齐；
- 句级可疑度分布过平 → 全文起伏不足。

本模块仅作本地演示，不代表线上正式报告口径。
"""

from __future__ import annotations

import math
from typing import Any, Dict, List

from .text_utils import split_sentences, tokenize

_LABELS = {
    "high": "分布过平",
    "mid": "轻度平滑",
    "low": "起伏自然",
}


def _mean_std(values: List[float]) -> tuple[float, float]:
    if not values:
        return 0.0, 0.0
    mean = sum(values) / float(len(values))
    var = sum((v - mean) ** 2 for v in values) / float(len(values))
    return mean, math.sqrt(max(0.0, var))


def _level(index: int) -> str:
    if index >= 70:
        return "high"
    if index >= 45:
        return "mid"
    return "low"


def analyze_flow_variance(text: str) -> Dict[str, Any]:
    sentences = split_sentences(text)
    lengths = [max(1, len(tokenize(s))) for s in sentences]
    if not lengths:
        return {
            "index": 0,
            "level": "low",
            "label": _LABELS["low"],
            "detail": {},
            "sentences": [],
        }

    # 无外部 PPL 时，用句长偏离与模板感弱信号构造局部可疑度
    mean_len, _ = _mean_std([float(x) for x in lengths])
    local: List[float] = []
    for s, n in zip(sentences, lengths):
        length_dev = abs(n - mean_len) / mean_len if mean_len > 0 else 0.0
        # 句越接近均值长度，可疑度略高；命中常见连接词再略抬高
        connectors = ("此外", "同时", "因此", "综上所述", "首先", "其次", "最后")
        tpl = 1.0 if any(c in s for c in connectors) else 0.0
        val = 0.65 * (1.0 - min(1.0, length_dev)) + 0.35 * tpl
        local.append(max(0.0, min(1.0, val)))

    mean, std = _mean_std(local)
    if mean + std <= 1e-9:
        dispersion = -1.0
    else:
        dispersion = (std - mean) / (std + mean)
    dispersion = max(-1.0, min(1.0, dispersion))
    index_susp = 100.0 * (1.0 - (dispersion + 1.0) / 2.0)

    len_mean, len_std = _mean_std([float(x) for x in lengths])
    cv = (len_std / len_mean) if len_mean > 0 else 0.0
    cv_ref = 0.8
    index_len = 100.0 * (1.0 - max(0.0, min(1.0, cv / cv_ref)))

    index = int(round(0.6 * index_susp + 0.4 * index_len))
    index = max(0, min(100, index))
    level = _level(index)

    return {
        "metric": "flow_variance",
        "title": "语流起伏度",
        "index": index,
        "level": level,
        "label": _LABELS[level],
        "detail": {
            "sentence_len_cv": round(cv, 4),
            "dispersion": round(dispersion, 4),
            "local_suspicion_mean": round(mean, 4),
        },
        "sentences": [
            {"text": s, "tokens": n, "local_suspicion": round(v, 4)}
            for s, n, v in zip(sentences, lengths, local)
        ],
    }
