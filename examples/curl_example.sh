#!/bin/bash
# ============================================
# 蓝鹰AI网关 (BlueEagle AI Gateway) - cURL 调用示例
# 支持模型：GPT-4o, Claude 4 Sonnet, Gemini 2.5 Pro 等
# ============================================

# ========== 配置 ==========
API_KEY="YOUR_API_KEY"  # 替换为你的 API Key（在 ahg.codes 控制台获取）
BASE_URL="https://ahg.codes/v1"

echo "=========================================="
echo "蓝鹰AI网关 cURL 调用示例"
echo "BlueEagle AI Gateway cURL Examples"
echo "=========================================="

# ========== 1. 基础对话 ==========
echo ""
echo ">>> 1. 基础对话 (GPT-4o)"
echo ""

curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "Say hello in 3 languages."}
    ],
    "temperature": 0.7,
    "max_tokens": 100
  }' | python3 -m json.tool 2>/dev/null || echo "请安装 jq 或 python3 以格式化输出"

# ========== 2. Claude 对话 ==========
echo ""
echo ">>> 2. Claude 4 Sonnet 对话"
echo ""

curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "claude-4-sonnet",
    "messages": [
      {"role": "user", "content": "What is the meaning of life? Answer in one sentence."}
    ],
    "max_tokens": 100
  }' | python3 -m json.tool 2>/dev/null

# ========== 3. Gemini 对话 ==========
echo ""
echo ">>> 3. Gemini 2.5 Pro 对话"
echo ""

curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gemini-2.5-pro",
    "messages": [
      {"role": "user", "content": "Explain quantum computing in simple terms."}
    ],
    "max_tokens": 100
  }' | python3 -m json.tool 2>/dev/null

# ========== 4. 流式输出 ==========
echo ""
echo ">>> 4. 流式输出 (Streaming)"
echo ""

curl -s "${BASE_URL}/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ${API_KEY}" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "user", "content": "Count from 1 to 5."}
    ],
    "stream": true
  }'

echo ""
echo ""
echo "=========================================="
echo "示例运行完毕！"
echo "Examples completed!"
echo "=========================================="
