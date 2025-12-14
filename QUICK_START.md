# 🚀 FireRedTTS2 快速开始

## 一键启动

```bash
./start.sh
```

## 访问服务

- **Web UI**: http://0.0.0.0:7860
- **API 文档**: http://0.0.0.0:7860/apidocs

## 三种使用方式

### 1️⃣ Web UI（推荐新手）

打开浏览器访问 http://0.0.0.0:7860

- 支持对话生成和独白生成
- 可视化参数调节
- 实时 GPU 状态监控

### 2️⃣ REST API（推荐开发者）

```bash
# 生成独白
curl -X POST http://localhost:7860/api/generate/monologue \
  -F "text=Hello, welcome to FireRedTTS2" \
  --output output.wav

# 生成对话
curl -X POST http://localhost:7860/api/generate/dialogue \
  -H "Content-Type: application/json" \
  -d '{
    "text_list": ["[S1]你好", "[S2]你也好"]
  }' \
  --output dialogue.wav
```

### 3️⃣ MCP 工具（推荐 AI Agent）

配置 MCP 客户端后：

```python
# 生成对话
result = await mcp_client.call_tool(
    "generate_dialogue",
    {"text_list": ["[S1]你好", "[S2]你也好"]}
)
```

详见 [MCP_GUIDE.md](MCP_GUIDE.md)

## 常用命令

```bash
# 查看日志
docker-compose logs -f

# 停止服务
docker-compose down

# 重启服务
docker-compose restart
```

## 完整文档

- [Docker 部署指南](DOCKER_DEPLOYMENT.md)
- [MCP 使用指南](MCP_GUIDE.md)
- [原始 README](README.md)
