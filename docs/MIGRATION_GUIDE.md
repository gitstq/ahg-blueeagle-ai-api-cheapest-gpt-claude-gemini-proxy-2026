# 迁移指南 | Migration Guide

## 从 OpenAI 官方迁移 | Migrating from OpenAI Official

只需修改一行代码即可完成迁移：

### Python

```python
# 修改前 | Before
client = OpenAI(api_key="sk-xxx")

# 修改后 | After
client = OpenAI(
    api_key="YOUR_BLUEEAGLE_KEY",
    base_url="https://ahg.codes/v1"
)
```

### Node.js

```javascript
// 修改前 | Before
const client = new OpenAI({ apiKey: "sk-xxx" });

// 修改后 | After
const client = new OpenAI({
  apiKey: "YOUR_BLUEEAGLE_KEY",
  baseURL: "https://ahg.codes/v1",
});
```

### cURL

```bash
# 修改前 | Before
curl https://api.openai.com/v1/chat/completions ...

# 修改后 | After
curl https://ahg.codes/v1/chat/completions \
  -H "Authorization: Bearer YOUR_BLUEEAGLE_KEY" ...
```

## 从其他中转站迁移 | Migrating from Other Proxies

同样只需修改 `base_url` 和 `api_key`，所有模型名称保持不变。

## 环境变量配置 | Environment Variable Setup

推荐使用环境变量管理 API Key：

```bash
export OPENAI_API_KEY="YOUR_BLUEEAGLE_KEY"
export OPENAI_BASE_URL="https://ahg.codes/v1"
```

配置后，所有使用 OpenAI SDK 的代码无需任何修改即可运行。

## 模型名称映射 | Model Name Mapping

蓝鹰AI网关使用与官方相同的模型名称，无需任何映射：

| 用途 | 模型名称 |
|:---|:---|
| 最强推理 | `o3-mini`, `o1` |
| 通用对话 | `gpt-4o`, `gpt-4o-mini` |
| Claude系列 | `claude-4-sonnet`, `claude-4-opus`, `claude-3.5-sonnet` |
| Gemini系列 | `gemini-2.5-pro`, `gemini-2.5-flash` |

## 常见问题 | FAQ

**Q: 支持流式输出吗？**
A: 完全支持，与OpenAI官方流式接口完全一致。

**Q: 支持 Function Calling 吗？**
A: 支持，所有模型均支持 Function Calling / Tool Use。

**Q: 有并发限制吗？**
A: 提供 generous 的并发限制，企业用户可申请更高额度。

**Q: 额度会过期吗？**
A: 不会，充值额度永久有效，永不清零。
