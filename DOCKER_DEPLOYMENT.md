# FireRedTTS2 Docker 部署指南

## 🚀 快速开始

### 拉取镜像

```bash
docker pull neosun/fireredtts2:v1.0.0
```

### 运行容器

```bash
docker run -d \
  --name fireredtts2 \
  --gpus all \
  -p 7860:7860 \
  neosun/fireredtts2:v1.0.0
```

### 检查服务状态

```bash
# 查看日志
docker logs fireredtts2

# 健康检查
curl http://localhost:7860/health
```

## 📚 API 文档

服务启动后，访问 Swagger API 文档：

```
http://localhost:7860/apidocs
```

## 🧪 API 测试

### 1. 健康检查

```bash
curl http://localhost:7860/health
```

响应：
```json
{
  "status": "ok",
  "gpu": true
}
```

### 2. GPU 状态查询

```bash
curl http://localhost:7860/api/gpu/status
```

响应：
```json
{
  "loaded": false,
  "gpu_memory": 0.0,
  "idle_time": 0
}
```

### 3. 独白生成（随机音色）

```bash
curl -X POST http://localhost:7860/api/generate/monologue \
  -F "text=Hello, this is a test" \
  -F "temperature=0.9" \
  -F "topk=30" \
  -o output.wav
```

### 4. 独白生成（声音克隆）

```bash
curl -X POST http://localhost:7860/api/generate/monologue \
  -F "text=Hello, this is a test" \
  -F "prompt_wav=@reference.wav" \
  -F "prompt_text=Reference text" \
  -F "temperature=0.9" \
  -F "topk=30" \
  -o output.wav
```

### 5. 对话生成

```bash
curl -X POST http://localhost:7860/api/generate/dialogue \
  -H "Content-Type: application/json" \
  -d '{
    "text_list": [
      "[S1]你好，欢迎使用 FireRedTTS2",
      "[S2]这是一个很棒的语音合成系统"
    ],
    "prompt_wav_list": [
      "examples/chat_prompt/zh/S1.flac",
      "examples/chat_prompt/zh/S2.flac"
    ],
    "prompt_text_list": [
      "[S1]参考文本1",
      "[S2]参考文本2"
    ],
    "temperature": 0.9,
    "topk": 30
  }' \
  -o dialogue.wav
```

### 6. GPU 释放

```bash
curl -X POST http://localhost:7860/api/gpu/offload
```

## ⚙️ 环境变量

| 变量 | 默认值 | 说明 |
|------|--------|------|
| `PORT` | 7860 | API 服务端口 |
| `PRETRAINED_DIR` | ./pretrained_models/FireRedTTS2 | 模型路径 |

自定义端口示例：

```bash
docker run -d \
  --name fireredtts2 \
  --gpus all \
  -p 8080:8080 \
  -e PORT=8080 \
  neosun/fireredtts2:v1.0.0
```

## 🔧 故障排查

### 容器无法启动

```bash
# 查看详细日志
docker logs fireredtts2

# 检查 GPU 可用性
docker run --rm --gpus all nvidia/cuda:12.6.0-base-ubuntu22.04 nvidia-smi
```

### API 响应慢

- 首次调用会加载模型，需要等待 30-60 秒
- 后续调用会复用已加载的模型，速度更快
- 可以通过 GPU 状态 API 查看模型加载状态

### 内存不足

- 确保 GPU 显存至少 9GB（bf16 模式）
- 如果显存不足，容器会自动退出

## 📊 性能指标

- **首次加载时间**: 30-60 秒
- **首包延迟**: 140ms（L20 GPU）
- **显存占用**: 9GB（bf16 模式）
- **支持语言**: 中文、英文、日语、韩语、法语、德语、俄语

## 🔒 安全建议

1. 不要在公网直接暴露 API 端口
2. 建议使用反向代理（如 Nginx）并配置认证
3. 限制请求频率，防止滥用
4. 定期更新镜像到最新版本

## 📝 版本历史

### v1.0.0 (2025-12-14)
- ✅ 初始版本发布
- ✅ 包含完整预训练模型（32GB）
- ✅ 支持独白和对话生成
- ✅ 支持声音克隆
- ✅ 支持多语言
- ✅ GPU 自动管理
- ✅ Swagger API 文档

## 🆘 获取帮助

- GitHub Issues: https://github.com/FireRedTeam/FireRedTTS2/issues
- Demo Page: https://fireredteam.github.io/demos/firered_tts_2/
- Paper: https://arxiv.org/abs/2509.02020

## 📄 许可证

Apache 2.0 License
