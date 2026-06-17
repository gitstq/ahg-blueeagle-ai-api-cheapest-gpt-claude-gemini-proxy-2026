<div align="center">

# 🦅 蓝鹰AI网关 | BlueEagle AI Gateway

### 全球顶尖大模型统一API网关 — 一站式接入所有主流AI模型
### The Unified API Gateway for World-Class AI Models

**🔥 仅需官方定价的 9% | Only 9% of Official Pricing**
**💰 1元 = 1美元官方额度 | 1 CNY = 1 USD Official Credit**

[![0.09x Pricing](https://img.shields.io/badge/Pricing-0.09x-ff6b6b?style=for-the-badge&labelColor=333)](https://ahg.codes)
[![1:1 Recharge](https://img.shields.io/badge/Recharge-1%3A1_Rate-51cf66?style=for-the-badge&labelColor=333)](https://ahg.codes)
[![100% Native Pool](https://img.shields.io/badge/Pool-100%25_Native_Official-339af0?style=for-the-badge&labelColor=333)](https://ahg.codes)
[![OpenAI Compatible](https://img.shields.io/badge/API-OpenAI_Compatible-ffd43b?style=for-the-badge&labelColor=333)](https://ahg.codes)
[![Free Trial](https://img.shields.io/badge/Trial-Free_Credits-cc5de8?style=for-the-badge&labelColor=333)](https://ahg.codes)
[![Zero Migration](https://img.shields.io/badge/Migration-Zero_Code_Changes-20c997?style=for-the-badge&labelColor=333)](https://ahg.codes)

[🌐 官方网站 Official Website](https://ahg.codes) | [🚀 立即注册 Register Now](https://ahg.codes)

---

> 💡 **一句话介绍 | TL;DR**
>
> 蓝鹰AI网关提供全球主流大模型的统一API接入服务，充值比例1:1（1元=1美元），消耗倍率仅0.09x，100%原生官方号池，完全兼容OpenAI接口规范，零代码迁移即可使用。
>
> BlueEagle AI Gateway provides unified API access to the world's leading AI models with 1:1 recharge rate (1 CNY = 1 USD), only 0.09x consumption multiplier, 100% native official account pool, and full OpenAI API compatibility for zero-code migration.

</div>

---

## ✨ 核心优势 | Core Advantages

| 优势 Advantage | 详情 Details |
|:---|:---|
| 💰 **0.09x 极致低价** | 消耗倍率仅为官方定价的9%，GPT-4o每百万token仅需约$0.45 |
| 💵 **1:1 充值比例** | 充1元人民币 = 1美元官方额度，无汇率损耗 |
| 🔒 **100% 原生号池** | 纯官方账号，无掺假、无共享、无二次中转 |
| 🔄 **智能负载均衡** | 多账号智能分发 + 毫秒级自动故障切换，99.9%可用性 |
| 🔌 **零代码迁移** | 完全兼容OpenAI接口规范，改一行base_url即可接入 |
| 🎁 **免费测试** | 注册即送测试额度，零成本体验全部模型 |
| ♾️ **永久有效** | 额度永不过期、不清零，按量计费用多少付多少 |
| 🌍 **全球加速** | 全球CDN节点部署，低延迟高速响应 |

---

## 📋 支持模型 | Supported Models

### 已支持 | Currently Supported

| 模型系列 Model Series | 支持模型 Supported Models | 官方价格 Official Price | 蓝鹰价格 BlueEagle Price |
|:---|:---|:---|:---|
| **OpenAI GPT** | GPT-4o, GPT-4o-mini, GPT-4-Turbo, GPT-3.5-Turbo, o1, o1-mini, o3-mini | $2.5~$30 / 1M tokens | **$0.23~$2.7** / 1M tokens |
| **Anthropic Claude** | Claude 4 Sonnet, Claude 4 Opus, Claude 3.5 Sonnet, Claude 3.5 Haiku, Claude 3 Opus | $3~$75 / 1M tokens | **$0.27~$6.75** / 1M tokens |
| **Google Gemini** | Gemini 2.5 Pro, Gemini 2.5 Flash, Gemini 2.0 Flash, Gemini 1.5 Pro | $0.15~$10 / 1M tokens | **$0.014~$0.9** / 1M tokens |
| **Antigravity** | Antigravity 全系列 | — | 极致低价 |

### 即将支持 | Coming Soon

- 🔜 **DeepSeek** — 深度求索全系列
- 🔜 **通义千问 Qwen** — 阿里云通义千问全系列
- 🔜 **Llama 3** — Meta Llama 3 全系列
- 🔜 **更多模型持续接入中... More models coming soon...**

> 📌 所有模型均通过统一API端点访问，无需为每个模型单独配置。

---

## 🚀 快速开始 | Quick Start

### 前置条件 | Prerequisites

1. 前往 [ahg.codes](https://ahg.codes) 注册账号
2. 在控制台获取你的 API Key
3. 将 `base_url` 替换为 `https://ahg.codes/v1`

### cURL 示例

```bash
curl https://ahg.codes/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "user", "content": "Hello, BlueEagle!"}
    ],
    "temperature": 0.7
  }'
```

### Python 示例

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://ahg.codes/v1"
)

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Hello, BlueEagle!"}
    ],
    temperature=0.7
)

print(response.choices[0].message.content)
```

### Node.js 示例

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  apiKey: "YOUR_API_KEY",
  baseURL: "https://ahg.codes/v1",
});

const response = await client.chat.completions.create({
  model: "gpt-4o",
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Hello, BlueEagle!" },
  ],
  temperature: 0.7,
});

console.log(response.choices[0].message.content);
```

> 📖 更多示例请查看 [`examples/`](./examples) 目录。

---

## 💰 充值与计费 | Pricing & Billing

### 计费规则 | Billing Rules

| 项目 Item | 说明 Details |
|:---|:---|
| 充值比例 | **1 CNY = 1 USD**（充1元 = 1美元额度） |
| 消耗倍率 | **0.09x**（仅为官方价格的9%） |
| 计费方式 | 按量计费（Pay-as-you-go） |
| 额度有效期 | **永久有效，永不清零** |
| 最低充值 | 低门槛，小额即可开始使用 |

### 价格对比示例 | Price Comparison Example

以 **GPT-4o** 为例（输入价格）：

| 平台 Platform | 价格 / 1M tokens |
|:---|:---|
| OpenAI 官方 | $2.50 |
| 其他中转站（平均） | $3.00 ~ $8.00 |
| **蓝鹰AI网关 BlueEagle** | **$0.225** ✅ |

> 💡 通过蓝鹰AI网关使用GPT-4o，成本仅为官方的 **9%**，节省高达 **91%**！

---

## ⚔️ 竞品对比 | Comparison

| 特性 Feature | 蓝鹰AI网关 BlueEagle | OpenAI 官方 | 其他中转站 Others |
|:---|:---:|:---:|:---:|
| 💰 价格倍率 | **0.09x** | 1x | 0.3x ~ 1.5x |
| 💵 充值比例 | **1:1** | — | 1:5 ~ 1:8 |
| 🔒 号池质量 | **100%原生官方** | 官方 | 混合/未知 |
| 🔄 故障切换 | **毫秒级自动** | — | 手动/无 |
| ⚡ 负载均衡 | **多账号智能** | — | 基础/无 |
| 🔌 API兼容性 | **OpenAI兼容** | OpenAI | 部分兼容 |
| 🎁 免费测试 | **注册即送** | 有限 | 通常无 |
| ♾️ 额度有效期 | **永久有效** | — | 30~90天 |
| 🌍 支持模型数 | **持续增长** | 仅OpenAI | 有限 |
| 🇨🇳 国内访问 | **直连可用** | 需代理 | 部分可用 |

---

## 🏗️ 项目结构 | Project Structure

```
BlueEagle-AI-Gateway/
├── README.md                 # 项目说明（本文件）
├── LICENSE                   # 开源协议
├── examples/
│   ├── python_example.py     # Python 调用示例
│   ├── node_example.js       # Node.js 调用示例
│   └── curl_example.sh       # cURL 调用示例
└── docs/
    └── MIGRATION_GUIDE.md    # 迁移指南
```

---

## 📞 联系与支持 | Contact & Support

- 🌐 **官方网站 Website**: [https://ahg.codes](https://ahg.codes)
- 📧 **邮箱 Email**: support@ahg.codes
- 💬 **注册即用 Register Now**: [https://ahg.codes](https://ahg.codes)

---

## ⚠️ 免责声明 | Disclaimer

本项目仓库仅用于宣传和展示 **蓝鹰AI网关（BlueEagle AI Gateway）** 的服务信息。用户在使用 [ahg.codes](https://ahg.codes) 提供的API服务时，请遵守相关法律法规及平台使用条款。本项目不对因使用API服务而产生的任何直接或间接损失承担责任。

This repository is for promotional and informational purposes only for **BlueEagle AI Gateway**. Users must comply with applicable laws and platform terms when using the API services provided by [ahg.codes](https://ahg.codes). This project assumes no liability for any direct or indirect damages arising from the use of the API services.

---

<div align="center">

**⭐ 如果这个项目对你有帮助，请给一个 Star！**
**⭐ If this project helps you, please give it a Star!**

Made with ❤️ by [BlueEagle AI Gateway](https://ahg.codes)

</div>
