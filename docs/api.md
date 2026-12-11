# AIGC Drop OpenAPI 说明

本文档为仓库内摘要，完整规格以线上文档与 `openapi.json` 为准。

- 文档站：<https://www.aigcdrop.com/developers/docs>
- 快速开始：<https://www.aigcdrop.com/developers/docs?doc=quickstart>
- 在线试调：<https://www.aigcdrop.com/developers/playground>
- 控制台：<https://www.aigcdrop.com/developers/console>
- OpenAPI 规格：<https://api.aigcdrop.cn/openapi/v1/openapi.json>

## 能力概览

| 能力 | 类型 | 说明 |
|------|------|------|
| 降重 / 降 AI 改写 | 同步 | 纯文本段落，一次调用同时降重与弱化 AI 痕迹 |
| 查 AIGC 率 | 异步 | 上传文档后返回 `taskId`，轮询或回调获取结果 |
| 余额查询 | 只读 | 查询账户可用字数与 Key 额度 |

- Base URL：`https://api.aigcdrop.cn`
- 与 Web / C 端共用字数余额；每账号最多 5 个 API Key
- 改写按输入计费字扣减，失败不扣费；查 AIGC 率每次固定扣 500 字，检测失败自动退回
- 成功以响应体 `code === 0` 为准

## 认证

在控制台创建 API Key（形如 `sk_sugao_*`），请求头二选一：

```http
Authorization: Bearer sk_sugao_xxxxxxxx
```

```http
X-Api-Key: sk_sugao_xxxxxxxx
```

请使用环境变量存放密钥，勿写入仓库。

## 1. 同步改写

`POST /openapi/v1/rewrite`

### 请求体

| 字段 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `text` | string | 是 | 纯文本段落；勿合并多段；单次最多 1000 计费字；勿传文件 / URL / Base64 |
| `lang` | string | 否 | `zh` / `en`；缺省按文本自动识别 |
| `model` | string | 否 | 缺省 `default`（当前服务端可忽略，预留扩展） |

### 请求示例

```bash
curl -X POST https://api.aigcdrop.cn/openapi/v1/rewrite \
  -H "Authorization: Bearer sk_sugao_xxx" \
  -H "Content-Type: application/json" \
  -d '{"text":"本段需要降重降AI的正文……","lang":"zh","model":"default"}'
```

### 成功响应示例

```json
{
  "code": 0,
  "message": "ok",
  "error": null,
  "requestId": "a1b2c3d4e5f6789012345678abcdef01",
  "data": {
    "text": "改写后的正文……",
    "usage": {
      "chars": 86,
      "deducted": 86,
      "lang": "zh",
      "memberUsed": 0,
      "cashUsed": 86,
      "keyId": 12
    }
  }
}
```

改写响应不含余额；需要核对余额时调用余额查询接口。

### 注意事项

- 客户端超时建议 ≥ 120 秒
- 批量逐段建议 ≤ 10 次/秒，批次间隔 1–2 秒
- 脚注可先替换为 `[[FN1]]` / `[[FN2]]` 等占位符，改写后确认仍在再还原
- 收到 `rateLimited` 时退避重试

## 2. 异步查 AIGC 率

`POST /openapi/v1/aigc/detect`（`multipart/form-data`）

| 字段 | 必填 | 说明 |
|------|------|------|
| `file` | 是 | `.doc` / `.docx` / `.txt` |
| `lang` | 否 | `zh` / `en` |

受理成功固定扣 500 字并返回 `taskId`；失败自动退字。可在控制台配置回调 URL，或轮询任务状态后再拉取诊断 / 在线查看 / 下载报告。

详见：<https://www.aigcdrop.com/developers/docs?doc=aigc-detect>

## 3. 余额查询

`GET /openapi/v1/account/balance`

无 Query / Body；由请求头 API Key 识别账户。

```bash
curl -X GET https://api.aigcdrop.cn/openapi/v1/account/balance \
  -H "Authorization: Bearer sk_sugao_xxx"
```

可用字数约等于 `balance + memberRemaining`。

## 常见错误码

| error | 含义 |
|-------|------|
| `unauthorized` | 缺少或无效 API Key |
| `textEmpty` / `textTooLong` | 文本为空或超过 1000 计费字 |
| `fileRequired` / `unsupportedFile` | 查 AIGC 率未上传或不支持的文件类型 |
| `footnoteLost` | 脚注占位符丢失（不扣费） |
| `insufficientBalance` / `insufficientKeyQuota` | 余额或 Key 额度不足 |
| `taskNotFound` / `taskNotReady` / `detectFailed` | 查 AIGC 率任务相关 |
| `rateLimited` | 限流，等待后重试 |
| `serviceUnavailable` | 服务暂时不可用 |

排障时请保留响应中的 `requestId`。

## AI Agent / LLM 接入

可将 [OpenAPI 规格](https://api.aigcdrop.cn/openapi/v1/openapi.json) 或文档站「复制给 Agent」内容粘贴到 Cursor / ChatGPT，用于生成各语言 SDK 调用代码。建议封装：

- `rewrite(text)`
- `detectAigc(file)`
- `getBalance()`
