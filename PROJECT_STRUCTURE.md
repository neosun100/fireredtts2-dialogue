# FireRedTTS2 项目结构

## 📁 目录结构

```
FireRedTTS2/
├── 🐳 Docker 相关
│   ├── Dockerfile              # Docker 镜像定义
│   ├── docker-compose.yml      # Docker Compose 配置
│   ├── .dockerignore          # Docker 忽略文件
│   ├── .env.example           # 环境变量模板
│   └── start.sh               # 一键启动脚本
│
├── 🚀 应用入口
│   ├── app.py                 # Flask 主应用（API + UI）
│   ├── gradio_ui.py           # 改进的 Gradio UI
│   ├── gradio_demo.py         # 原始 Gradio Demo
│   └── mcp_server.py          # MCP 服务器
│
├── 🧠 核心代码
│   ├── fireredtts2/           # 核心模块
│   │   ├── fireredtts2.py    # 主模型类
│   │   ├── llm/              # 语言模型
│   │   ├── codec/            # 音频编解码器
│   │   └── utils/            # 工具函数
│   └── gpu_manager.py         # GPU 资源管理器
│
├── 📚 文档
│   ├── README.md              # 原始项目说明
│   ├── QUICK_START.md         # 快速开始指南
│   ├── DOCKER_DEPLOYMENT.md   # Docker 部署指南
│   ├── MCP_GUIDE.md           # MCP 使用指南
│   └── PROJECT_STRUCTURE.md   # 本文件
│
├── 🎯 配置文件
│   ├── requirements.txt       # Python 依赖
│   ├── setup.py              # 安装配置
│   └── mcp_config.json       # MCP 配置示例
│
├── 📦 模型和数据
│   ├── pretrained_models/    # 预训练模型
│   ├── examples/             # 示例音频
│   └── outputs/              # 输出目录
│       ├── uploads/          # 上传文件
│       └── generated/        # 生成音频
│
└── 🧪 测试
    └── test_deployment.sh     # 部署测试脚本
```

## 🔑 核心文件说明

### Docker 相关

- **Dockerfile**: 基于 NVIDIA CUDA 镜像，安装 PyTorch 和依赖
- **docker-compose.yml**: 配置 GPU 支持、端口映射、卷挂载
- **start.sh**: 自动选择 GPU、检查端口、启动服务

### 应用层

- **app.py**: Flask 应用，提供 REST API 和挂载 Gradio UI
- **gradio_ui.py**: 改进的 Web UI，支持中文、深色模式、参数说明
- **mcp_server.py**: MCP 服务器，提供程序化工具接口

### 核心功能

- **gpu_manager.py**: 统一管理 GPU 资源，自动加载/卸载模型
- **fireredtts2/**: 原始项目核心代码，包含模型、编解码器等

## 🔄 数据流

### Web UI 流程
```
用户 → Gradio UI → gpu_manager → FireRedTTS2 → 音频输出
```

### API 流程
```
HTTP 请求 → Flask API → gpu_manager → FireRedTTS2 → 音频响应
```

### MCP 流程
```
MCP 客户端 → mcp_server.py → gpu_manager → FireRedTTS2 → 结果返回
```

## 🎛️ 三种模式对比

| 特性 | Web UI | REST API | MCP |
|------|--------|----------|-----|
| 入口文件 | gradio_ui.py | app.py | mcp_server.py |
| 访问方式 | 浏览器 | HTTP | 工具调用 |
| 适用场景 | 交互式使用 | Web/移动应用 | AI Agent |
| GPU 管理 | 共享 | 共享 | 共享 |
| 文档位置 | UI 内置 | /apidocs | MCP_GUIDE.md |

## 🔧 扩展指南

### 添加新的 API 端点

在 `app.py` 中添加：

```python
@app.route('/api/new_endpoint', methods=['POST'])
def new_endpoint():
    """新端点
    ---
    tags:
      - Custom
    """
    # 实现逻辑
    pass
```

### 添加新的 MCP 工具

在 `mcp_server.py` 中添加：

```python
@mcp.tool()
def new_tool(param: str) -> dict:
    """新工具说明"""
    # 实现逻辑
    pass
```

### 修改 UI

编辑 `gradio_ui.py`，使用 Gradio 组件构建界面。

## 📊 资源占用

- **Docker 镜像**: ~8GB
- **模型文件**: ~3GB
- **运行时显存**: ~9GB (bf16) / ~14GB (fp32)
- **CPU 内存**: ~4GB

## 🔗 依赖关系

```
app.py
├── flask (Web 框架)
├── gradio_ui.py (UI)
│   └── fireredtts2 (核心)
├── gpu_manager.py (GPU 管理)
└── fireredtts2 (核心)

mcp_server.py
├── fastmcp (MCP 框架)
├── gpu_manager.py (GPU 管理)
└── fireredtts2 (核心)
```

## 🚀 启动流程

1. **start.sh** 检查环境并选择 GPU
2. **docker-compose** 启动容器
3. **app.py** 初始化 Flask 和 Gradio
4. **gpu_manager** 等待首次调用
5. 用户访问触发模型加载
6. 空闲超时后自动卸载

## 💡 最佳实践

1. **开发**: 直接运行 `python app.py`
2. **生产**: 使用 Docker 部署
3. **调试**: 查看 `docker-compose logs -f`
4. **性能**: 调整 `GPU_IDLE_TIMEOUT`
5. **扩展**: 多 GPU 启动多个容器
