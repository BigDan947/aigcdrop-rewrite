"""本地文本特征演示：语流起伏与句法模式重复。"""

from .flow_variance import analyze_flow_variance
from .syntax_pattern import analyze_syntax_pattern

__all__ = ["analyze_flow_variance", "analyze_syntax_pattern"]
