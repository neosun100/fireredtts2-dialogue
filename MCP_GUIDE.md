# FireRedTTS2 MCP 工具使用指南

## 简介

FireRedTTS2 提供了 Model Context Protocol (MCP) 接口，允许通过程序化方式调用语音合成功能。

## 配置

将以下配置添加到你的 MCP 客户端配置文件：

```json
{
  "mcpServers": {
    "fireredtts2": {
      "command": "python3",
      "args": ["/path/to/FireRedTTS2/mcp_server.py"],
      "env": {
        "PRETRAINED_DIR": "/path/to/pretrained_models/FireRedTTS2",
        "GPU_IDLE_TIMEOUT": "600"
      }
    }
  }
}
```

## 可用工具

### 1. generate_dialogue

生成多人对话音频。

**参数：**
- `text_list` (List[str], 必需): 对话文本列表，格式如 `["[S1]你好", "[S2]你也好"]`
- `prompt_wav_list` (List[str], 可选): 提示音频路径列表，用于音色克隆
- `prompt_text_list` (List[str], 可选): 提示文本列表
- `temperature` (float, 默认 0.9): 生成温度 (0.1-1.5)
- `topk` (int, 默认 30): Top-K 采样参数 (1-100)
- `output_path` (str, 默认 "output_dialogue.wav"): 输出文件路径

**返回：**
```json
{
  "status": "success",
  "output_path": "output_dialogue.wav",
  "duration": 15.5
}
```

**示例：**
```python
result = await mcp_client.call_tool(
    "generate_dialogue",
    {
        "text_list": [
            "[S1]你好，欢迎使用FireRedTTS2",
            "[S2]这个系统真不错，支持多人对话"
        ],
        "temperature": 0.9,
        "topk": 30,
        "output_path": "my_dialogue.wav"
    }
)
```

### 2. generate_monologue

生成单人独白音频。

**参数：**
- `text` (str, 必需): 要合成的文本
- `prompt_wav` (str, 可选): 提示音频路径
- `prompt_text` (str, 可选): 提示文本
- `temperature` (float, 默认 0.9): 生成温度
- `topk` (int, 默认 30): Top-K 采样参数
- `output_path` (str, 默认 "output_monologue.wav"): 输出文件路径

**返回：**
```json
{
  "status": "success",
  "output_path": "output_monologue.wav",
  "duration": 8.2
}
```

**示例：**
```python
result = await mcp_client.call_tool(
    "generate_monologue",
    {
        "text": "Hello everyone, welcome to FireRedTTS2",
        "output_path": "hello.wav"
    }
)
```

### 3. get_gpu_status

获取 GPU 状态信息。

**参数：** 无

**返回：**
```json
{
  "loaded": true,
  "idle_time": 45.2,
  "gpu_memory": 8.5
}
```

**示例：**
```python
status = await mcp_client.call_tool("get_gpu_status", {})
```

### 4. offload_gpu

强制释放 GPU 显存。

**参数：** 无

**返回：**
```json
{
  "status": "offloaded",
  "message": "GPU memory released"
}
```

**示例：**
```python
result = await mcp_client.call_tool("offload_gpu", {})
```

## MCP 与 API 的区别

| 特性 | MCP | REST API |
|------|-----|----------|
| 调用方式 | 程序化工具调用 | HTTP 请求 |
| 适用场景 | AI Agent、自动化脚本 | Web 应用、移动应用 |
| GPU 管理 | 共享 GPU 管理器 | 共享 GPU 管理器 |
| 文档 | 工具函数注释 | Swagger UI |
| 认证 | 本地进程通信 | 可添加 API Key |

## 最佳实践

1. **GPU 管理**: 所有工具共享同一个 GPU 管理器，会在空闲 10 分钟后自动释放显存
2. **错误处理**: 所有工具都会在出错时自动释放 GPU
3. **批量处理**: 对于大量任务，建议使用 `generate_dialogue` 一次生成多句
4. **音色克隆**: 提供高质量的参考音频（3-10秒）效果最佳

## 故障排除

### 工具无法连接
- 检查 `mcp_server.py` 路径是否正确
- 确认 Python 环境已安装所有依赖
- 查看 MCP 客户端日志

### GPU 内存不足
- 调用 `offload_gpu` 工具释放显存
- 减少 `GPU_IDLE_TIMEOUT` 值
- 使用 `use_bf16=True` 减少显存占用

### 生成质量问题
- 调整 `temperature` 参数（降低以获得更稳定的输出）
- 调整 `topk` 参数（降低以获得更保守的采样）
- 提供更好的参考音频用于音色克隆
