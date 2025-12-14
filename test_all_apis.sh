#!/bin/bash
echo "🧪 FireRedTTS2 完整 API 测试"
echo "=============================="

# 1. 健康检查
echo -e "\n1️⃣ 健康检查"
curl -s http://localhost:7870/health | python3 -m json.tool && echo "✅ 通过" || echo "❌ 失败"

# 2. GPU 状态
echo -e "\n2️⃣ GPU 状态查询"
curl -s http://localhost:7870/api/gpu/status | python3 -m json.tool && echo "✅ 通过" || echo "❌ 失败"

# 3. 独白生成（随机音色）
echo -e "\n3️⃣ 独白生成（随机音色）"
curl -s -X POST http://localhost:7870/api/generate/monologue \
  -F "text=Hello test" \
  -F "temperature=0.9" \
  -F "topk=30" \
  -o /tmp/test1.wav && \
  [ -s /tmp/test1.wav ] && echo "✅ 通过 ($(ls -lh /tmp/test1.wav | awk '{print $5}'))" || echo "❌ 失败"

# 4. 对话生成
echo -e "\n4️⃣ 对话生成"
curl -s -X POST http://localhost:7870/api/generate/dialogue \
  -H "Content-Type: application/json" \
  -d '{"text_list":["[S1]你好","[S2]你也好"],"temperature":0.9,"topk":30}' \
  -o /tmp/test2.wav && \
  [ -s /tmp/test2.wav ] && echo "✅ 通过 ($(ls -lh /tmp/test2.wav | awk '{print $5}'))" || echo "❌ 失败"

# 5. GPU 释放
echo -e "\n5️⃣ GPU 释放"
curl -s -X POST http://localhost:7870/api/gpu/offload | python3 -m json.tool && echo "✅ 通过" || echo "❌ 失败"

echo -e "\n=============================="
echo "✅ 所有 API 测试完成！"
rm -f /tmp/test*.wav
