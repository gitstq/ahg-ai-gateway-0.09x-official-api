<div align="center">

# 🦅 蓝鹰AI网关 | BlueEagle AI Gateway

### 全球顶尖大模型统一API网关 — 一个API，接入所有AI
### World-Class AI Models at 9% of the Cost — One API to Access All AI

[![0.09x Ultra Low Rate](https://img.shields.io/badge/倍率-0.09x-ff6b6b?style=for-the-badge&labelColor=333)](https://ahg.codes)
[![1:1 Recharge](https://img.shields.io/badge/充值-1%3A1-51cf66?style=for-the-badge&labelColor=333)](https://ahg.codes)
[![Official API Pool](https://img.shields.io/badge/号池-100%25原生官方-339af0?style=for-the-badge&labelColor=333)](https://ahg.codes)
[![Free Trial](https://img.shields.io/badge/免费测试-注册即送-ffd43b?style=for-the-badge&labelColor=333)](https://ahg.codes)
[![OpenAI Compatible](https://img.shields.io/badge/兼容-OpenAI接口规范-845ef7?style=for-the-badge&labelColor=333)](https://ahg.codes)

**🌐 官方网站：[https://ahg.codes](https://ahg.codes)**

[快速开始](#-快速开始--quick-start) · [支持模型](#-支持模型--supported-models) · [充值说明](#-充值与计费--pricing) · [竞品对比](#%EF%B8%8F-竞品对比--comparison) · [联系我们](#-联系与支持--contact)

</div>

---

## 📖 项目简介 | About

**蓝鹰AI网关（BlueEagle AI Gateway）** 是一款面向开发者和企业的高质量AI大模型API中转服务。通过统一API接口，用户可以无缝接入 OpenAI GPT、Anthropic Claude、Google Gemini 等全球顶尖大模型。

**BlueEagle AI Gateway** is a premium AI model API gateway for developers and enterprises. Access OpenAI GPT, Anthropic Claude, Google Gemini and more through a single unified API endpoint.

> 💡 **核心亮点 | Key Highlights**
> - 💰 **0.09x 超低倍率** — 仅为官方定价的 **9%**，极致性价比
> - 💵 **1:1 充值比例** — 充 1 元人民币 = 1 美元官方额度
> - 🏆 **100% 原生官方号池** — 无掺假、无共享、无二次中转
> - 🔄 **智能负载均衡** — 多账号毫秒级自动故障切换
> - 🔌 **零代码迁移** — 完全兼容 OpenAI 接口规范

---

## ✨ 核心优势 | Core Advantages

| 优势 | 说明 |
|------|------|
| 💰 **0.09x 超低消耗倍率** | 仅为官方定价的9%，使用GPT-4o每百万Token仅需约$0.45 |
| 💵 **1:1 充值比例** | 充1元人民币=1美元官方额度，无汇率溢价 |
| 🏆 **100%原生官方号池** | 所有API请求直连官方服务器，无掺假、无共享、无二次中转 |
| 🔄 **智能负载均衡** | 多账号智能分发 + 毫秒级自动故障切换，99.9%可用性 |
| 🔌 **零代码迁移** | 完全兼容OpenAI接口规范，仅需修改 `base_url` 即可接入 |
| 🎁 **免费测试** | 注册即送测试额度，零成本体验所有模型 |
| ♾️ **额度永久有效** | 充值额度永不过期、不清零，用多少付多少 |

---

## 📋 支持模型 | Supported Models

### 🟢 已上线 | Available Now

| 模型系列 | 支持模型 | 官方倍率参考 | 蓝鹰价格 |
|----------|----------|-------------|----------|
| **OpenAI GPT** | GPT-4o, GPT-4o-mini, GPT-4-Turbo, GPT-4, GPT-3.5-Turbo, o1, o1-mini, o3-mini | $5~$60/1M tokens | **0.09x** |
| **Anthropic Claude** | Claude 4 Sonnet, Claude 4 Opus, Claude 3.5 Sonnet, Claude 3.5 Haiku, Claude 3 Opus, Claude 3 Sonnet | $3~$75/1M tokens | **0.09x** |
| **Google Gemini** | Gemini 2.5 Pro, Gemini 2.5 Flash, Gemini 2.0 Flash, Gemini 1.5 Pro | $0.15~$10/1M tokens | **0.09x** |
| **Antigravity** | Antigravity 全系列 | — | **0.09x** |

### 🟡 即将上线 | Coming Soon

- 🔵 **DeepSeek** — 深度求索全系列
- 🟠 **通义千问** — 阿里云Qwen全系列
- 🟣 **Llama 3** — Meta开源大模型
- 🟢 **更多模型持续接入中...**

> 📌 **提示**：所有模型均以 **0.09x** 统一倍率计费，无论原价高低，一律享受9折优惠。

---

## 🚀 快速开始 | Quick Start

### 前置条件 | Prerequisites

1. 访问 [https://ahg.codes](https://ahg.codes) 注册账号
2. 获取你的 API Key（注册即送免费测试额度）
3. 将 `base_url` 替换为 `https://ahg.codes/v1`

### 1️⃣ cURL 示例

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

### 2️⃣ Python 示例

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

### 3️⃣ Node.js 示例

```javascript
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: 'YOUR_API_KEY',
  baseURL: 'https://ahg.codes/v1'
});

const response = await client.chat.completions.create({
  model: 'gpt-4o',
  messages: [
    { role: 'system', content: 'You are a helpful assistant.' },
    { role: 'user', content: 'Hello, BlueEagle!' }
  ],
  temperature: 0.7
});

console.log(response.choices[0].message.content);
```

### 4️⃣ 流式输出（Streaming）

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://ahg.codes/v1"
)

stream = client.chat.completions.create(
    model="gpt-4o",
    messages=[{"role": "user", "content": "写一首关于AI的诗"}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

> 💡 **迁移指南**：如果你已经在使用 OpenAI SDK，只需将 `base_url` 改为 `https://ahg.codes/v1`，将 `api_key` 改为蓝鹰的 API Key，其他代码无需任何修改！

---

## 💰 充值与计费 | Pricing

### 计费方式 | How It Works

| 项目 | 说明 |
|------|------|
| **充值比例** | 1 元人民币 = 1 美元官方额度（1:1） |
| **消耗倍率** | 0.09x（仅为官方定价的 9%） |
| **计费单位** | 按 Token 实际消耗计费，用多少付多少 |
| **额度有效期** | **永久有效，永不清零** |
| **最低充值** | 无最低限制，丰俭由人 |

### 💡 费用计算示例 | Cost Examples

| 使用场景 | 官方价格 | 蓝鹰价格（0.09x） | 节省 |
|----------|---------|-------------------|------|
| GPT-4o 输入 1M tokens | $2.50 | **$0.225** | 91% |
| GPT-4o 输出 1M tokens | $10.00 | **$0.90** | 91% |
| Claude 3.5 Sonnet 输入 1M tokens | $3.00 | **$0.27** | 91% |
| Claude 3.5 Sonnet 输出 1M tokens | $15.00 | **$1.35** | 91% |
| Gemini 2.5 Pro 输入 1M tokens | $1.25 | **$0.1125** | 91% |
| Gemini 2.5 Pro 输出 1M tokens | $10.00 | **$0.90** | 91% |

> 📌 **实际案例**：充值 10 元人民币 = 10 美元额度。使用 GPT-4o 进行日常对话，大约可以处理 **数百万 tokens** 的请求。

---

## ⚔️ 竞品对比 | Comparison

| 对比维度 | 🔥 蓝鹰AI网关 | 其他中转站A | 其他中转站B | 官方直连 |
|----------|-------------|-----------|-----------|---------|
| **消耗倍率** | **0.09x** | 0.3x~0.5x | 0.5x~1.0x | 1.0x |
| **充值比例** | **1:1** | 1:5~1:7 | 1:8~1:10 | 按美元 |
| **号池质量** | **100%原生官方** | 混合/不确定 | 共享号池 | 官方 |
| **支持模型数** | **50+** | 20~30 | 10~20 | 各自官网 |
| **故障切换** | **毫秒级自动** | 手动/慢 | 无 | 无 |
| **免费测试** | ✅ 注册即送 | ❌ | ❌ | ✅ 有限 |
| **额度有效期** | **永久有效** | 30~90天 | 按月清零 | 按月 |
| **OpenAI兼容** | ✅ 完全兼容 | ⚠️ 部分兼容 | ❌ | — |
| **支付方式** | **支付宝/微信** | 加密货币 | 加密货币 | 信用卡 |

---

## 📞 联系与支持 | Contact & Support

- 🌐 **官方网站**：[https://ahg.codes](https://ahg.codes)
- 📧 **邮箱支持**：通过官网联系
- 💬 **技术支持**：注册后通过官网获取专属技术支持

---

## ⚠️ 免责声明 | Disclaimer

本项目仓库仅用于 **蓝鹰AI网关（BlueEagle AI Gateway）** 的产品宣传与技术推广目的。所有API服务均通过官方网站 [https://ahg.codes](https://ahg.codes) 提供。

本仓库中提及的第三方模型名称（如 GPT、Claude、Gemini 等）均为各自版权所有者的商标。本仓库不隶属于 OpenAI、Anthropic、Google 或其他任何第三方公司。

使用本服务时，请遵守相关法律法规及各AI模型提供商的使用条款。

---

<div align="center">

**⭐ 如果这个项目对你有帮助，请给一个 Star！**

**If you find this project helpful, please give it a Star! ⭐**

Made with ❤️ by [BlueEagle AI Gateway](https://ahg.codes)

</div>
