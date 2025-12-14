# FireRedTTS2 对话生成系统

[English](README.md) | [简体中文](README_CN.md) | [繁體中文](README_TW.md) | [日本語](README_JP.md)

[![Docker Hub](https://img.shields.io/docker/v/neosun/fireredtts2-allinone?label=Docker&logo=docker)](https://hub.docker.com/r/neosun/fireredtts2-allinone)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)

> 基于 FireRedTTS2 的多说话人对话生成系统，支持 Whisper 自动识别和 4 说话人对话

![UI 界面](https://img.aws.xin/uPic/Firefox%202025-12-14%2017.08.34.png)

## ✨ 功能特性

- 🎙️ **多说话人支持** - 支持最多 4 个说话人的对话生成
- 🎤 **Whisper 自动识别** - 集成 Whisper Turbo 自动识别参考音频文本
- 🔊 **音色克隆** - 零样本声音克隆，上传参考音频即可
- 🎲 **随机音色** - 自动生成随机音色，无需参考音频
- 🌍 **多语言支持** - 支持中文、英文、日语、韩语等多种语言
- 🚀 **一键部署** - Docker 镜像包含所有模型，开箱即用
- 🎨 **友好界面** - 基于 Gradio 的 Web UI，操作简单直观

## 🚀 快速开始

### 方式一：Docker 运行（推荐）

```bash
# 拉取镜像
docker pull neosun/fireredtts2-allinone:latest

# 启动服务
docker run -d \
  --name fireredtts2 \
  --gpus all \
  -p 7860:7860 \
  neosun/fireredtts2-allinone:latest

# 访问 Web UI
open http://localhost:7860
```

### 方式二：源码运行

```bash
# 克隆仓库
git clone https://github.com/neosun100/fireredtts2-dialogue.git
cd fireredtts2-dialogue

# 创建环境
conda create -n fireredtts2 python=3.11
conda activate fireredtts2

# 安装依赖
pip install torch==2.7.1 torchvision==0.22.1 torchaudio==2.7.1 --index-url https://download.pytorch.org/whl/cu126
pip install -r requirements.txt
pip install -e .
pip install openai-whisper

# 下载模型
git lfs install
git clone https://huggingface.co/FireRedTeam/FireRedTTS2 pretrained_models/FireRedTTS2

# 启动服务
python gradio_demo_whisper.py --pretrained-dir "./pretrained_models/FireRedTTS2"
```

## 📖 使用说明

### 1. 输入对话文本

在文本框中输入对话内容，每行一句。可以添加说话人标记 `[S1]`、`[S2]`、`[S3]`、`[S4]`，也可以不加（系统自动分配）。

```
[S1]你好，欢迎使用 FireRedTTS2
[S2]这是一个很棒的语音合成系统
[S1]支持多说话人对话
[S2]非常强大
```

### 2. 选择音色模式

- **音色克隆**：上传参考音频，克隆指定音色
- **随机音色**：系统自动生成随机音色

### 3. 上传参考音频（音色克隆模式）

为每个说话人上传 3-10 秒的清晰人声音频：

1. 点击 "Speaker 1/2/3/4" 展开面板
2. 上传参考音频文件
3. 点击 "🎤 识别" 按钮自动识别文本（或手动输入）

### 4. 生成语音

点击 "🎵 生成语音" 按钮，等待生成完成后即可播放和下载。

## 🔧 配置说明

### 环境变量

| 变量 | 说明 | 默认值 |
|------|------|--------|
| `PORT` | 服务端口 | 7860 |
| `PRETRAINED_DIR` | 模型路径 | ./pretrained_models/FireRedTTS2 |

### Docker 端口映射

```bash
docker run -d \
  --name fireredtts2 \
  --gpus all \
  -p 8080:7860 \          # 映射到本地 8080 端口
  -e PORT=7860 \
  neosun/fireredtts2-allinone:latest
```

## 🏗️ 技术栈

- **核心模型**: [FireRedTTS2](https://github.com/FireRedTeam/FireRedTTS2)
- **语音识别**: Whisper Turbo
- **深度学习**: PyTorch 2.7.1
- **Web 框架**: Gradio 6.x
- **容器化**: Docker + NVIDIA CUDA 12.6

## 📊 系统要求

- **GPU**: NVIDIA GPU with 9GB+ VRAM
- **CUDA**: 12.6+
- **Python**: 3.11
- **Docker**: 20.10+ (可选)

## 🎯 性能指标

- **首次加载**: 30-60 秒
- **首包延迟**: 140ms (L20 GPU)
- **显存占用**: 9GB (bf16 模式)
- **支持语言**: 7 种（中、英、日、韩、法、德、俄）
- **最大对话长度**: 3 分钟（4 说话人）

## 📝 更新日志

### v1.0.0 (2025-12-14)

- ✅ 支持 4 个说话人对话生成
- ✅ 集成 Whisper Turbo 自动识别
- ✅ 音色克隆和随机音色模式
- ✅ Docker all-in-one 镜像
- ✅ 友好的 Gradio Web UI
- ✅ 多语言支持

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 📄 许可证

本项目基于 Apache 2.0 许可证开源。详见 [LICENSE](LICENSE) 文件。

## 🙏 致谢

- [FireRedTTS2](https://github.com/FireRedTeam/FireRedTTS2) - 核心 TTS 模型
- [OpenAI Whisper](https://github.com/openai/whisper) - 语音识别
- [Gradio](https://gradio.app/) - Web UI 框架

## ⭐ Star History

[![Star History Chart](https://api.star-history.com/svg?repos=neosun100/fireredtts2-dialogue&type=Date)](https://star-history.com/#neosun100/fireredtts2-dialogue&Date)

## 📱 关注公众号

![公众号](https://img.aws.xin/uPic/扫码_搜索联合传播样式-标准色版.png)

---

**Made with ❤️ by NeoSun**
