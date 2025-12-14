# FireRedTTS2 使用示例

## 🚀 启动服务

```bash
# 一键启动
./start.sh

# 或手动启动
export NVIDIA_VISIBLE_DEVICES=0
docker-compose up -d
```

## 1️⃣ Web UI 使用示例

### 对话生成（音色克隆）

1. 访问 http://0.0.0.0:7860
2. 选择"对话生成"标签
3. 输入对话文本：
   ```
   [S1]你好，欢迎来到我们的播客节目
   [S2]很高兴能参加这期节目
   [S1]今天我们要聊聊人工智能的发展
   [S2]这是一个非常有趣的话题
   ```
4. 勾选"使用音色克隆"
5. 输入提示音频路径：
   ```
   examples/chat_prompt/zh/S1.flac
   examples/chat_prompt/zh/S2.flac
   ```
6. 输入提示文本：
   ```
   [S1]啊，可能说更适合美国市场应该是什么样子
   [S2]比如具体一点的，他觉得最大的一个跟他预想的不一样的是在什么地方
   ```
7. 调整参数（可选）：
   - Temperature: 0.9
   - Top-K: 30
8. 点击"生成对话"

### 独白生成（随机音色）

1. 选择"独白生成"标签
2. 输入文本：
   ```
   Hello everyone, welcome to FireRedTTS2. This is an advanced text-to-speech system.
   ```
3. 不勾选"使用音色克隆"
4. 点击"生成独白"

## 2️⃣ REST API 使用示例

### 健康检查

```bash
curl http://localhost:7860/health
```

**响应：**
```json
{
  "status": "ok",
  "gpu": true
}
```

### GPU 状态查询

```bash
curl http://localhost:7860/api/gpu/status
```

**响应：**
```json
{
  "loaded": true,
  "idle_time": 15.3,
  "gpu_memory": 8.5
}
```

### 生成独白（随机音色）

```bash
curl -X POST http://localhost:7860/api/generate/monologue \
  -F "text=Hello, this is a test of FireRedTTS2" \
  -F "temperature=0.9" \
  -F "topk=30" \
  --output test_monologue.wav
```

### 生成独白（音色克隆）

```bash
curl -X POST http://localhost:7860/api/generate/monologue \
  -F "text=你好，这是一个测试" \
  -F "prompt_wav=@examples/chat_prompt/zh/S1.flac" \
  -F "prompt_text=[S1]啊，可能说更适合美国市场" \
  -F "temperature=0.9" \
  -F "topk=30" \
  --output test_clone.wav
```

### 生成对话

```bash
curl -X POST http://localhost:7860/api/generate/dialogue \
  -H "Content-Type: application/json" \
  -d '{
    "text_list": [
      "[S1]你好，欢迎使用FireRedTTS2",
      "[S2]这个系统真不错",
      "[S1]它支持多人对话生成",
      "[S2]而且音质很自然"
    ],
    "prompt_wav_list": [
      "examples/chat_prompt/zh/S1.flac",
      "examples/chat_prompt/zh/S2.flac"
    ],
    "prompt_text_list": [
      "[S1]啊，可能说更适合美国市场应该是什么样子",
      "[S2]比如具体一点的，他觉得最大的一个跟他预想的不一样的是在什么地方"
    ],
    "temperature": 0.9,
    "topk": 30
  }' \
  --output dialogue.wav
```

### 释放 GPU

```bash
curl -X POST http://localhost:7860/api/gpu/offload
```

**响应：**
```json
{
  "status": "offloaded"
}
```

## 3️⃣ MCP 工具使用示例

### 配置 MCP 客户端

在 MCP 客户端配置文件中添加：

```json
{
  "mcpServers": {
    "fireredtts2": {
      "command": "docker",
      "args": [
        "exec",
        "-i",
        "fireredtts2",
        "python3",
        "/app/mcp_server.py"
      ]
    }
  }
}
```

### Python 示例

```python
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

# 连接到 MCP 服务器
server_params = StdioServerParameters(
    command="docker",
    args=["exec", "-i", "fireredtts2", "python3", "/app/mcp_server.py"]
)

async with stdio_client(server_params) as (read, write):
    async with ClientSession(read, write) as session:
        # 初始化
        await session.initialize()
        
        # 生成对话
        result = await session.call_tool(
            "generate_dialogue",
            {
                "text_list": [
                    "[S1]你好，欢迎使用FireRedTTS2",
                    "[S2]这个系统真不错"
                ],
                "prompt_wav_list": [
                    "examples/chat_prompt/zh/S1.flac",
                    "examples/chat_prompt/zh/S2.flac"
                ],
                "prompt_text_list": [
                    "[S1]啊，可能说更适合美国市场",
                    "[S2]比如具体一点的"
                ],
                "temperature": 0.9,
                "topk": 30,
                "output_path": "/app/outputs/my_dialogue.wav"
            }
        )
        
        print(f"生成成功: {result['output_path']}")
        print(f"时长: {result['duration']}秒")
        
        # 查看 GPU 状态
        status = await session.call_tool("get_gpu_status", {})
        print(f"GPU 状态: {status}")
        
        # 释放 GPU
        await session.call_tool("offload_gpu", {})
```

### 生成独白

```python
result = await session.call_tool(
    "generate_monologue",
    {
        "text": "Hello, welcome to FireRedTTS2",
        "temperature": 0.9,
        "topk": 30,
        "output_path": "/app/outputs/hello.wav"
    }
)
```

### 音色克隆

```python
result = await session.call_tool(
    "generate_monologue",
    {
        "text": "你好，这是一个测试",
        "prompt_wav": "examples/chat_prompt/zh/S1.flac",
        "prompt_text": "[S1]啊，可能说更适合美国市场",
        "output_path": "/app/outputs/clone.wav"
    }
)
```

## 🎛️ 参数调优指南

### Temperature

- **0.1-0.5**: 非常稳定，适合正式场合
- **0.6-0.9**: 平衡，推荐值
- **1.0-1.5**: 更随机，适合创意内容

### Top-K

- **1-10**: 非常保守，输出稳定
- **20-40**: 平衡，推荐值
- **50-100**: 更多样化

### 音色克隆

**最佳实践：**
- 参考音频：3-10 秒
- 音质：清晰，无背景噪音
- 内容：与目标文本风格相似

## 🔧 高级用法

### 批量生成

```bash
# 创建批量任务脚本
cat > batch_generate.sh << 'EOF'
#!/bin/bash
for i in {1..10}; do
  curl -X POST http://localhost:7860/api/generate/monologue \
    -F "text=This is test number $i" \
    --output "output_$i.wav"
  echo "Generated $i/10"
done
EOF

chmod +x batch_generate.sh
./batch_generate.sh
```

### 多语言混合

```python
text_list = [
    "[S1]Hello, 你好",
    "[S2]こんにちは, 안녕하세요",
    "[S1]Bonjour, Привет"
]
```

### 长对话生成

```python
# 支持最长 3 分钟对话
text_list = [f"[S{i%2+1}]这是第{i}句话" for i in range(100)]
```

## 📊 性能监控

### 查看 GPU 使用

```bash
# 实时监控
watch -n 1 'docker exec fireredtts2 nvidia-smi'

# 查看显存
docker exec fireredtts2 nvidia-smi --query-gpu=memory.used,memory.total --format=csv
```

### 查看日志

```bash
# 实时日志
docker-compose logs -f

# 最近 100 行
docker-compose logs --tail=100
```

## 🐛 常见问题

### 生成速度慢

```bash
# 检查 GPU 是否被使用
docker exec fireredtts2 nvidia-smi

# 确保使用 bf16
# 在 app.py 中已默认启用
```

### 音质不佳

- 降低 temperature (0.7-0.8)
- 降低 topk (20-25)
- 使用更好的参考音频

### 显存不足

```bash
# 手动释放
curl -X POST http://localhost:7860/api/gpu/offload

# 或减少 GPU_IDLE_TIMEOUT
export GPU_IDLE_TIMEOUT=30
docker-compose restart
```

## 📝 最佳实践

1. **首次使用**: 从 Web UI 开始，熟悉参数
2. **开发集成**: 使用 REST API
3. **AI Agent**: 使用 MCP 工具
4. **生产环境**: 配置负载均衡和监控
5. **性能优化**: 调整 GPU_IDLE_TIMEOUT 平衡性能和显存
