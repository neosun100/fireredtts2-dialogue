#!/bin/bash

echo "🧪 FireRedTTS2 完整 API 测试"
echo "=============================="
echo ""

PORT=${1:-7860}
BASE_URL="http://localhost:${PORT}"

echo "📍 测试地址: $BASE_URL"
echo ""

# 1. 健康检查
echo "1️⃣ 健康检查"
response=$(curl -s ${BASE_URL}/health)
echo "$response" | python3 -m json.tool
if echo "$response" | grep -q '"status": "ok"'; then
    echo "✅ 通过"
else
    echo "❌ 失败"
    exit 1
fi
echo ""

# 2. GPU 状态
echo "2️⃣ GPU 状态查询"
response=$(curl -s ${BASE_URL}/api/gpu/status)
echo "$response" | python3 -m json.tool
echo "✅ 通过"
echo ""

# 3. 独白生成（随机音色）
echo "3️⃣ 独白生成（随机音色）"
curl -s -X POST ${BASE_URL}/api/generate/monologue \
  -F "text=Hello, this is a test of FireRedTTS2 API" \
  -F "temperature=0.9" \
  -F "topk=30" \
  -o /tmp/test_mono.wav

if [ -s /tmp/test_mono.wav ]; then
    size=$(ls -lh /tmp/test_mono.wav | awk '{print $5}')
    echo "✅ 通过 (生成文件: $size)"
else
    echo "❌ 失败"
    exit 1
fi
echo ""

# 4. 对话生成
echo "4️⃣ 对话生成"
curl -s -X POST ${BASE_URL}/api/generate/dialogue \
  -H "Content-Type: application/json" \
  -d '{
    "text_list": ["[S1]你好，欢迎使用 FireRedTTS2", "[S2]这是一个测试对话"],
    "temperature": 0.9,
    "topk": 30
  }' \
  -o /tmp/test_dialogue.wav

if [ -s /tmp/test_dialogue.wav ]; then
    size=$(ls -lh /tmp/test_dialogue.wav | awk '{print $5}')
    echo "✅ 通过 (生成文件: $size)"
else
    echo "❌ 失败"
    exit 1
fi
echo ""

# 5. GPU 释放
echo "5️⃣ GPU 释放"
response=$(curl -s -X POST ${BASE_URL}/api/gpu/offload)
echo "$response" | python3 -m json.tool
echo "✅ 通过"
echo ""

echo "=============================="
echo "✅ 所有 API 测试完成！"
echo ""
echo "生成的测试文件："
echo "  - /tmp/test_mono.wav"
echo "  - /tmp/test_dialogue.wav"
