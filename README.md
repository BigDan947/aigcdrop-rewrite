# AIGC Drop

面向毕业论文、课程作业与学术文稿场景的 **AIGC 检测 + 语义降重** 工具。

上传文稿即可做提交前自查，定位 AI 痕迹与高相似表述；再按段落做语义级改写，尽量保留研究原意、专业术语与行文结构，形成「检测 → 降重 → 人工复核」的短闭环。同时提供 **OpenAPI v1**，方便开发者、机构与 AI Agent 对接改写、查 AIGC 率与余额查询能力。

本仓库为项目说明与接入文档整理仓，收录界面预览、使用说明与 API 摘要；Web 端与 OpenAPI 共用字数余额。

# 在线体验：<https://www.aigcdrop.cn>  

另附：开发者文档：<https://www.aigcdrop.cn/developers/docs>

## 功能特性

- **论文 AIGC 检测**：提交前自查文稿中的 AI 痕迹分布，支持段落级疑似度参考
- **语义降重 / 降 AIGC**：按段落优化高相似、高 AI 痕迹表述，尽量保留研究原意与专业术语
- **润色式改写**：对需再润色的段落做语义级优化，便于人工复核后提交
- **OpenAPI v1**：提供 RESTful 接口，支持同步改写、异步查 AIGC 率、余额查询；可对接自有系统 / LLM / AI Agent
- **本地特征演示**：语流起伏度、句法模式重复度等示例脚本，便于理解预检信号
- **按字计费**：下单前可见估价；API 按输入计费字扣减，失败不扣费
- **多端访问**：PC / 平板 / 手机均可使用

## 界面预览

### 首页概览

![首页概览](./images/home-hero.png)

### 主流检测通测对比

![主流检测通测对比](./images/home-platform-compare.png)

### 用户反馈

![用户反馈](./images/user-feedback.png)

### AIGC 检测

![AIGC 检测](./images/aigc-detect.png)

### 降重 / 语义改写

![降重改写](./images/rewrite-lab.png)

### 个人中心

![个人中心](./images/user-center.png)

## 快速开始（Web）

1. 打开 [AIGC 检测](https://www.aigcdrop.cn/reduceAigc)，上传文稿了解 AI 痕迹分布
2. 进入 [降重改写](https://www.aigcdrop.cn/reduceWeight)，按估价确认后启动语义优化
3. 在线核对优化稿，必要时局部再改后导出

## 相关链接

| 说明 | 链接 |
|------|------|
| 官网 | <https://www.aigcdrop.cn> |
| AIGC 检测 | <https://www.aigcdrop.cn/reduceAigc> |
| 降重 / 降 AIGC | <https://www.aigcdrop.cn/reduceWeight> |
| 开发者文档 | <https://www.aigcdrop.com/developers/docs> |
| 在线试调 | <https://www.aigcdrop.com/developers/playground> |
| OpenAPI 规格 | <https://api.aigcdrop.cn/openapi/v1/openapi.json> |
| 套餐说明 | <https://www.aigcdrop.cn/pricing> |
| 商务合作 | <https://www.aigcdrop.cn/partner> |

## 仓库结构

```text
.
├── README.md
├── requirements.txt
├── images/                 # 界面截图
├── docs/                   # API / 指标说明
├── config/                 # 默认配置
├── src/metrics/            # 本地特征演示代码
│   ├── flow_variance.py    # 语流起伏度（原语流突发度）
│   └── syntax_pattern.py   # 句法模式重复度（原句法同构与重复度）
├── scripts/                # CLI 试跑入口
├── examples/               # 样例文本
├── tests/                  # 冒烟测试
├── fixtures/               # 测试夹具（占位）
├── tools/                  # 辅助工具（占位）
├── data/samples/           # 数据样例（占位）
└── assets/                 # 静态资源（占位）
```

### 本地特征演示

```bash
conda run -n work python scripts/run_flow_variance.py --pretty
conda run -n work python scripts/run_syntax_pattern.py --pretty
```

说明见 [`docs/metrics-overview.md`](./docs/metrics-overview.md)。本地结果仅供学习调试，正式检测以线上报告为准。

## OpenAPI 接入

系统已开放 **OpenAPI v1**，适合接入自有业务、批量处理或 AI Agent。

### 改写介绍页

![OpenAPI 改写介绍](./images/openapi-intro.png)

### 接口文档（降重 / 降 AI）

![OpenAPI 接口文档](./images/openapi-docs-rewrite.png)

### 在线试调

![OpenAPI 在线试调](./images/openapi-playground.png)

| 能力 | 方法 | 路径 |
|------|------|------|
| 同步改写（降重 / 降 AI） | `POST` | `/openapi/v1/rewrite` |
| 异步查 AIGC 率 | `POST` | `/openapi/v1/aigc/detect` |
| 余额查询 | `GET` | `/openapi/v1/account/balance` |

- **Base URL**：`https://api.aigcdrop.cn`
- **规格文件**：<https://api.aigcdrop.cn/openapi/v1/openapi.json>
- **认证**：`Authorization: Bearer <apiKey>` 或 `X-Api-Key: <apiKey>`（控制台创建，形如 `sk_sugao_*`；每账号最多 5 个 Key，与 C 端共用余额）
- **改写限制**：仅纯文本段落，单次最多 1000 计费字；勿合并多段，勿传 Word/PDF / URL / Base64
- **成功判定**：以响应体 `code === 0` 为准，勿只看 HTTP 状态码
- **脚注占位**：可使用 `[[FN1]]` 等形式，改写后需确认占位符仍在再还原

### 改写示例（cURL）

```bash
curl -X POST https://api.aigcdrop.cn/openapi/v1/rewrite \
  -H "Authorization: Bearer sk_sugao_xxx" \
  -H "Content-Type: application/json" \
  -d '{"text":"本段需要降重降AI的正文……","lang":"zh"}'
```

成功响应示例：

```json
{
  "code": 0,
  "message": "ok",
  "error": null,
  "requestId": "…",
  "data": {
    "text": "改写后的正文……",
    "usage": { "chars": 86, "deducted": 86, "lang": "zh" }
  }
}
```

更完整的参数、错误码与回调说明见 [`docs/api.md`](./docs/api.md)，或直接查阅：

- [接口文档](https://www.aigcdrop.com/developers/docs)
- [在线试调](https://www.aigcdrop.com/developers/playground)
- [控制台（创建 API Key）](https://www.aigcdrop.com/developers/console)

## 说明与免责

检测与降重结果仅供参考，不替代学校或机构的正式检测结论。请以知网、维普等官方平台报告为准。
