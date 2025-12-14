# FireRedTTS2 All-in-One Docker Image

🔥 **多人对话语音合成系统** - 开箱即用，无需额外下载模型

## 快速开始

```bash
# 拉取镜像
docker pull neosun/fireredtts2:latest

# 启动服务（自动选择 GPU）
docker run -d \
  --name fireredtts2 \
  --gpus all \
  -p 7870:7860 \
  -e GPU_IDLE_TIMEOUT=60 \
  neosun/fireredtts2:latest

# 等待健康检查通过
docker ps --filter name=fireredtts2

# 访问服务
# API 文档: http://localhost:7870/apidocs/
# 健康检查: http://localhost:7870/health
```

## 特性

✅ **All-in-One**: 模型文件已内置，无需额外下载  
✅ **GPU 加速**: 支持 NVIDIA GPU，自动管理显存  
✅ **多语言**: 支持中英日韩法德俄 7 种语言  
✅ **多人对话**: 支持 3 分钟 4 人对话生成  
✅ **音色克隆**: 零样本语音克隆  
✅ **低延迟**: 首包延迟仅 140ms  
✅ **健康检查**: 自动健康监控  

## API 端点

### 1. 健康检查
```bash
curl http://localhost:7870/health
```

### 2. GPU 状态
```bash
curl http://localhost:7870/api/gpu/status
```

### 3. 生成独白
```bash
curl -X POST http://localhost:7870/api/generate/monologue \
  -F "text=Hello, welcome to FireRedTTS2" \
  -F "temperature=0.9" \
  -F "topk=30" \
  --output output.wav
```

### 4. 生成对话
```bash
curl -X POST http://localhost:7870/api/generate/dialogue \
  -H "Content-Type: application/json" \
  -d '{
    "text_list": ["[S1]你好", "[S2]你也好"],
    "temperature": 0.9,
    "topk": 30
  }' \
  --output dialogue.wav
```

### 5. 释放 GPU
```bash
curl -X POST http://localhost:7870/api/gpu/offload
```

## 环境变量

| 变量 | 说明 | 默认值 |
|------|------|--------|
| PORT | 服务端口 | 7860 |
| GPU_IDLE_TIMEOUT | GPU 空闲超时（秒） | 60 |
| NVIDIA_VISIBLE_DEVICES | GPU ID | all |

## 资源需求

- **GPU**: NVIDIA GPU with CUDA 12.6+
- **显存**: 9GB (bf16) / 14GB (fp32)
- **内存**: 4GB
- **磁盘**: 12GB

## 完整示例

```bash
# 使用特定 GPU
docker run -d \
  --name fireredtts2 \
  --gpus '"device=0"' \
  -p 7870:7860 \
  -e GPU_IDLE_TIMEOUT=120 \
  neosun/fireredtts2:latest

# 查看日志
docker logs -f fireredtts2

# 停止服务
docker stop fireredtts2

# 删除容器
docker rm fireredtts2
```

## 版本

- `latest`: 最新版本
- `v1.0`: 稳定版本 1.0

## 链接

- **GitHub**: https://github.com/FireRedTeam/FireRedTTS2
- **技术报告**: https://arxiv.org/abs/2509.02020
- **Demo**: https://fireredteam.github.io/demos/firered_tts_2/

## 许可证

Apache 2.0
