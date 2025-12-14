# 🔥 FireRedTTS2 Docker 版本

> 一键部署，三种模式，统一 GPU 管理

## ⚡ 快速开始

```bash
# 1. 克隆项目
git clone https://github.com/FireRedTeam/FireRedTTS2.git
cd FireRedTTS2

# 2. 一键启动
./start.sh

# 3. 访问服务
# Web UI:  http://0.0.0.0:7860
# API 文档: http://0.0.0.0:7860/apidocs
```

## 🎯 三种访问模式

### 🌐 模式一：Web UI
**适合**: 交互式使用、快速测试

```
访问 http://0.0.0.0:7860
- 对话生成（多人对话）
- 独白生成（单人朗读）
- 音色克隆 / 随机音色
- 实时 GPU 监控
```

### 🔌 模式二：REST API
**适合**: Web/移动应用集成

```bash
# 生成独白
curl -X POST http://localhost:7860/api/generate/monologue \
  -F "text=Hello" --output output.wav

# 查看 API 文档
open http://0.0.0.0:7860/apidocs
```

### 🤖 模式三：MCP 工具
**适合**: AI Agent、自动化脚本

```python
result = await mcp_client.call_tool(
    "generate_dialogue",
    {"text_list": ["[S1]你好", "[S2]你也好"]}
)
```

## ✨ 核心特性

- ✅ **自动 GPU 管理**: 延迟加载、自动卸载、手动释放
- ✅ **智能 GPU 选择**: 自动选择显存占用最少的 GPU
- ✅ **低显存占用**: bf16 推理，显存从 14GB 降至 9GB
- ✅ **三模式统一**: Web UI + API + MCP 共用一个容器
- ✅ **生产就绪**: 健康检查、错误处理、自动重启

## 📚 文档导航

| 文档 | 说明 |
|------|------|
| [QUICK_START.md](QUICK_START.md) | 快速开始指南 |
| [DOCKER_DEPLOYMENT.md](DOCKER_DEPLOYMENT.md) | 完整部署文档 |
| [MCP_GUIDE.md](MCP_GUIDE.md) | MCP 使用指南 |
| [USAGE_EXAMPLES.md](USAGE_EXAMPLES.md) | 使用示例 |
| [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) | 项目结构 |
| [DEPLOYMENT_SUMMARY.md](DEPLOYMENT_SUMMARY.md) | 部署总结 |

## 🔧 配置

```bash
# .env 文件
PORT=7860                    # 服务端口
GPU_IDLE_TIMEOUT=60          # GPU 空闲超时（秒）
NVIDIA_VISIBLE_DEVICES=0     # GPU ID
```

## 🧪 测试

```bash
# 运行测试
./test_deployment.sh

# 验证文件
./verify_setup.sh
```

## 📊 性能

- **首包延迟**: 140ms (L20 GPU)
- **显存占用**: 9GB (bf16)
- **支持时长**: 3 分钟对话
- **支持语言**: 7 种（中英日韩法德俄）

## 🆚 与原版对比

| 特性 | 原版 | Docker 版 |
|------|------|-----------|
| 部署方式 | 手动安装 | 一键启动 |
| GPU 管理 | 手动 | 自动 |
| 访问方式 | Gradio | UI + API + MCP |
| 显存优化 | 14GB | 9GB (bf16) |
| 生产就绪 | ❌ | ✅ |

## 🔗 相关链接

- [原始项目](https://github.com/FireRedTeam/FireRedTTS2)
- [技术报告](https://arxiv.org/abs/2509.02020)
- [Demo 页面](https://fireredteam.github.io/demos/firered_tts_2/)
- [模型下载](https://huggingface.co/FireRedTeam/FireRedTTS2)

## 📝 许可证

Apache 2.0 - 详见 [LICENSE](LICENSE)

## 🙏 致谢

感谢 FireRedTeam 提供的优秀开源项目！
