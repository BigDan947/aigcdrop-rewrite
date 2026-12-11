"""指标模块冒烟测试。"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.metrics.flow_variance import analyze_flow_variance
from src.metrics.syntax_pattern import analyze_syntax_pattern


SAMPLE = Path(ROOT / "examples" / "sample_zh.txt").read_text(encoding="utf-8")


class MetricsSmokeTest(unittest.TestCase):
    def test_flow_variance_range(self) -> None:
        result = analyze_flow_variance(SAMPLE)
        self.assertIn("index", result)
        self.assertGreaterEqual(result["index"], 0)
        self.assertLessEqual(result["index"], 100)
        self.assertTrue(result["sentences"])

    def test_syntax_pattern_range(self) -> None:
        result = analyze_syntax_pattern(SAMPLE)
        self.assertIn("index", result)
        self.assertGreaterEqual(result["index"], 0)
        self.assertLessEqual(result["index"], 100)
        self.assertIn("components", result)


if __name__ == "__main__":
    unittest.main()
