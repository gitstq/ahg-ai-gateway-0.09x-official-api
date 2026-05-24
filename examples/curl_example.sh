#!/bin/bash
# ============================================
# BlueEagle AI Gateway - cURL 示例
# 蓝鹰AI网关 cURL 调用示例
#
# 官方网站: https://ahg.codes
# ============================================

# 配置 | Configuration
API_KEY="YOUR_API_KEY"  # 替换为你的蓝鹰API Key
BASE_URL="https://ahg.codes/v1"

echo "🦅 蓝鹰AI网关 cURL 示例 | BlueEagle AI Gateway cURL Examples"
echo "🌐 API Base URL: ${BASE_URL}"
echo "📋 官方网站: https://ahg.codes"
echo "============================================================"
echo ""

# ============================================
# 示例1: GPT-4o 基础对话
# ============================================
echo "=== 示例1: GPT-4o 基础对话 ==="
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "Hello, BlueEagle!"}
    ],
    "temperature": 0.7,
    "max_tokens": 256
  }' | python3 -m json.tool 2>/dev/null || echo "请安装 python3 或直接查看原始JSON输出"
echo ""
echo ""

# ============================================
# 示例2: Claude 3.5 Sonnet
# ============================================
echo "=== 示例2: Claude 3.5 Sonnet ==="
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "claude-3-5-sonnet-20241022",
    "messages": [
      {"role": "user", "content": "What is the meaning of life?"}
    ],
    "temperature": 0.7,
    "max_tokens": 256
  }' | python3 -m json.tool 2>/dev/null || echo "请安装 python3 或直接查看原始JSON输出"
echo ""
echo ""

# ============================================
# 示例3: Gemini 2.5 Pro
# ============================================
echo "=== 示例3: Gemini 2.5 Pro ==="
curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gemini-2.5-pro",
    "messages": [
      {"role": "user", "content": "Explain machine learning in one paragraph."}
    ],
    "temperature": 0.7,
    "max_tokens": 256
  }' | python3 -m json.tool 2>/dev/null || echo "请安装 python3 或直接查看原始JSON输出"
echo ""
echo ""

# ============================================
# 示例4: 流式输出 (Streaming)
# ============================================
echo "=== 示例4: 流式输出 (GPT-4o Streaming) ==="
curl "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "user", "content": "Say hello in 5 languages."}
    ],
    "stream": true
  }'
echo ""
echo ""

# ============================================
# 示例5: 查看可用模型列表
# ============================================
echo "=== 示例5: 查看可用模型列表 ==="
curl -s "${BASE_URL}/models" \
  -H "Authorization: Bearer ${API_KEY}" | python3 -m json.tool 2>/dev/null || echo "请安装 python3 或直接查看原始JSON输出"
echo ""

echo "============================================================"
echo "✅ 示例执行完毕"
echo "💡 获取API Key: https://ahg.codes"
echo "💡 使用前请将 API_KEY 替换为你的真实密钥"
