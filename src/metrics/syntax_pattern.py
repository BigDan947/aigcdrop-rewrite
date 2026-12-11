"""句法模式重复度（原「句法同构与重复度」演示实现）。

组合信号：
- 骨架重复占比
- 字符 n-gram 重复率
- 词 bigram 重复率
- 常见模板连接命中率

本模块仅作本地演示，不代表线上正式报告口径。
"""

from __future__ import annotations

from collections import Counter
from typing import Any, Dict, List, Sequence

from .text_utils import skeletonize, split_sentences, tokenize

_LABELS = {
    "high": "句法高度同构",
    "mid": "存在模板化倾向",
    "low": "句式较自然",
}

_TEMPLATES = (
    "在…方面",
    "不仅…而且",
    "通过…实现",
    "随着…发展",
    "综上所述",
    "首先",
    "其次",
    "最后",
    "一方面",
    "另一方面",
)


def _level(index: int) -> str:
    if index >= 70:
        return "high"
    if index >= 45:
        return "mid"
    return "low"


def _ngrams(items: Sequence[str], n: int) -> List[str]:
    if n <= 0 or len(items) < n:
        return []
    return ["".join(items[i : i + n]) for i in range(len(items) - n + 1)]


def _repeat_ratio(grams: List[str]) -> float:
    if not grams:
        return 0.0
    counts = Counter(grams)
    unique = len(counts)
    return 1.0 - (unique / float(len(grams)))


def _template_hit(text: str) -> bool:
    if "综上所述" in text or "一方面" in text or "另一方面" in text:
        return True
    if "首先" in text and ("其次" in text or "最后" in text):
        return True
    if "随着" in text and "发展" in text:
        return True
    if "通过" in text and "实现" in text:
        return True
    if "不仅" in text and "而且" in text:
        return True
    if "在" in text and "方面" in text:
        return True
    return False


def analyze_syntax_pattern(text: str) -> Dict[str, Any]:
    sentences = split_sentences(text)
    n_sent = len(sentences)
    if n_sent == 0:
        return {
            "index": 0,
            "level": "low",
            "label": _LABELS["low"],
            "components": {},
            "sentences": [],
        }

    skeletons = [skeletonize(s) for s in sentences]
    skel_counts = Counter(s for s in skeletons if len(s) >= 3)
    repeated = {s for s, c in skel_counts.items() if c >= 2}
    skeleton_repeat_ratio = (
        sum(1 for s in skeletons if len(s) >= 3 and s in repeated) / float(n_sent)
    )

    joined_chars = list("".join(sentences))
    char_repeat = _repeat_ratio(_ngrams(joined_chars, 3))

    all_tokens: List[str] = []
    for s in sentences:
        all_tokens.extend(tokenize(s))
    word_repeat = _repeat_ratio(_ngrams(all_tokens, 2))

    template_hits = [_template_hit(s) for s in sentences]
    template_ratio = sum(1 for h in template_hits if h) / float(n_sent)

    weights = {
        "skeleton_repeat_ratio": 0.35,
        "char_ngram_repeat": 0.25,
        "word_bigram_repeat": 0.25,
        "template_ratio": 0.15,
    }
    components = {
        "skeleton_repeat_ratio": round(skeleton_repeat_ratio, 4),
        "char_ngram_repeat": round(char_repeat, 4),
        "word_bigram_repeat": round(word_repeat, 4),
        "template_ratio": round(template_ratio, 4),
    }
    raw = sum(weights[k] * components[k] for k in weights) / sum(weights.values())
    index = max(0, min(100, int(round(raw * 100))))
    level = _level(index)

    return {
        "metric": "syntax_pattern",
        "title": "句法模式重复度",
        "index": index,
        "level": level,
        "label": _LABELS[level],
        "components": components,
        "sentences": [
            {
                "text": s,
                "skeleton": sk,
                "template_hit": hit,
            }
            for s, sk, hit in zip(sentences, skeletons, template_hits)
        ],
    }
