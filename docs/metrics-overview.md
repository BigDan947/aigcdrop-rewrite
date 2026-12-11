# 本地文本特征演示

仓库内提供两个**演示级**指标模块，便于理解 AIGC 预检中常见的局部特征。  
线上正式报告仍以服务端综合引擎为准，本地结果仅供学习与调试。

## 模块对照

| 演示模块 | 文件 | 对应概念 |
|----------|------|----------|
| 语流起伏度 | `src/metrics/flow_variance.py` | 原「语流突发度」 |
| 句法模式重复度 | `src/metrics/syntax_pattern.py` | 原「句法同构与重复度」 |

## 快速试跑

在仓库根目录执行：

```bash
conda run -n work python scripts/run_flow_variance.py --pretty
conda run -n work python scripts/run_syntax_pattern.py --pretty
conda run -n work python -m unittest tests/test_metrics_smoke.py
```

## 输出字段

- `index`：0–100 整数，越高越偏「过平 / 同构」
- `level`：`high` / `mid` / `low`
- `label`：中文可读标签
- `detail` / `components`：中间量，便于排查
