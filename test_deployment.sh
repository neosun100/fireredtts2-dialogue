#!/bin/bash

set -e

echo "🧪 FireRedTTS2 部署测试"
echo "======================="

PORT=${PORT:-7860}
BASE_URL="http://localhost:$PORT"

# 等待服务启动
echo "⏳ 等待服务启动..."
for i in {1..30}; do
    if curl -s "$BASE_URL/health" > /dev/null 2>&1; then
        echo "✅ 服务已启动"
        break
    fi
    if [ $i -eq 30 ]; then
        echo "❌ 服务启动超时"
        exit 1
    fi
    sleep 2
done

# 测试健康检查
echo ""
echo "📋 测试健康检查..."
response=$(curl -s "$BASE_URL/health")
if echo "$response" | grep -q "ok"; then
    echo "✅ 健康检查通过"
else
    echo "❌ 健康检查失败"
    exit 1
fi

# 测试 GPU 状态
echo ""
echo "📋 测试 GPU 状态..."
response=$(curl -s "$BASE_URL/api/gpu/status")
if echo "$response" | grep -q "loaded"; then
    echo "✅ GPU 状态查询成功"
    echo "$response" | python3 -m json.tool
else
    echo "❌ GPU 状态查询失败"
    exit 1
fi

# 测试 Web UI
echo ""
echo "📋 测试 Web UI..."
status_code=$(curl -s -o /dev/null -w "%{http_code}" "$BASE_URL/")
if [ "$status_code" = "200" ]; then
    echo "✅ Web UI 可访问"
else
    echo "❌ Web UI 访问失败 (HTTP $status_code)"
    exit 1
fi

# 测试 API 文档
echo ""
echo "📋 测试 API 文档..."
status_code=$(curl -s -o /dev/null -w "%{http_code}" "$BASE_URL/apidocs")
if [ "$status_code" = "200" ]; then
    echo "✅ API 文档可访问"
else
    echo "❌ API 文档访问失败 (HTTP $status_code)"
    exit 1
fi

# 测试独白生成
echo ""
echo "📋 测试独白生成 API..."
curl -X POST "$BASE_URL/api/generate/monologue" \
  -F "text=Hello, this is a test" \
  -F "temperature=0.9" \
  -F "topk=30" \
  -o test_output.wav \
  -s

if [ -f "test_output.wav" ] && [ -s "test_output.wav" ]; then
    echo "✅ 独白生成成功"
    rm test_output.wav
else
    echo "❌ 独白生成失败"
    exit 1
fi

# 测试 GPU 释放
echo ""
echo "📋 测试 GPU 释放..."
response=$(curl -s -X POST "$BASE_URL/api/gpu/offload")
if echo "$response" | grep -q "offloaded"; then
    echo "✅ GPU 释放成功"
else
    echo "❌ GPU 释放失败"
    exit 1
fi

echo ""
echo "🎉 所有测试通过！"
echo "======================="
echo "📱 Web UI:  $BASE_URL"
echo "📚 API 文档: $BASE_URL/apidocs"
