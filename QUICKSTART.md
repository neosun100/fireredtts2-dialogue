# FireRedTTS2 快速开始

## 🚀 5 分钟上手

### 步骤 1: 拉取镜像

```bash
docker pull neosun/fireredtts2:v1.0.0
```

### 步骤 2: 启动服务

```bash
docker run -d \
  --name fireredtts2 \
  --gpus all \
  -p 7860:7860 \
  neosun/fireredtts2:v1.0.0
```

### 步骤 3: 等待服务就绪

```bash
# 查看日志，等待看到 "FireRedTTS2 API 服务已启动"
docker logs -f fireredtts2
```

### 步骤 4: 测试服务

```bash
# 健康检查
curl http://localhost:7860/health

# 应该返回: {"status":"ok","gpu":true}
```

### 步骤 5: 生成第一个语音

```bash
curl -X POST http://localhost:7860/api/generate/monologue \
  -F "text=你好，欢迎使用 FireRedTTS2" \
  -F "temperature=0.9" \
  -F "topk=30" \
  -o my_first_audio.wav
```

🎉 完成！你已经生成了第一个语音文件 `my_first_audio.wav`

## 📚 更多示例

### 英文语音

```bash
curl -X POST http://localhost:7860/api/generate/monologue \
  -F "text=Hello, welcome to FireRedTTS2" \
  -o english.wav
```

### 多语言混合

```bash
curl -X POST http://localhost:7860/api/generate/monologue \
  -F "text=Hello 你好 こんにちは" \
  -o multilingual.wav
```

### 对话生成

```bash
curl -X POST http://localhost:7860/api/generate/dialogue \
  -H "Content-Type: application/json" \
  -d '{
    "text_list": [
      "[S1]你好，今天天气真不错",
      "[S2]是啊，很适合出去走走"
    ]
  }' \
  -o conversation.wav
```

### 声音克隆

```bash
# 准备一个参考音频文件 reference.wav
curl -X POST http://localhost:7860/api/generate/monologue \
  -F "text=这是克隆的声音" \
  -F "prompt_wav=@reference.wav" \
  -F "prompt_text=参考音频的文本内容" \
  -o cloned.wav
```

## 🌐 Web 界面

访问 Swagger API 文档进行交互式测试：

```
http://localhost:7860/apidocs
```

## 🛑 停止服务

```bash
docker stop fireredtts2
docker rm fireredtts2
```

## 💡 提示

1. **首次调用较慢**: 第一次生成语音时需要加载模型（30-60秒），后续调用会快很多
2. **显存要求**: 至少需要 9GB GPU 显存
3. **音频质量**: 调整 `temperature` 和 `topk` 参数可以控制生成质量
   - `temperature`: 0.8-1.0（越高越多样化）
   - `topk`: 20-50（越小越稳定）

## 📖 完整文档

- [部署指南](DOCKER_DEPLOYMENT.md)
- [部署报告](DEPLOYMENT_REPORT.md)
- [项目 README](README.md)

## ❓ 遇到问题？

查看日志：
```bash
docker logs fireredtts2
```

检查 GPU：
```bash
docker exec fireredtts2 nvidia-smi
```

重启服务：
```bash
docker restart fireredtts2
```
