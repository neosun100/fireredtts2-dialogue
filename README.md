# FireRedTTS2 Dialogue Generation System

[English](README.md) | [简体中文](README_CN.md) | [繁體中文](README_TW.md) | [日本語](README_JP.md)

[![Docker Hub](https://img.shields.io/docker/v/neosun/fireredtts2-allinone?label=Docker&logo=docker)](https://hub.docker.com/r/neosun/fireredtts2-allinone)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)

> Multi-speaker dialogue generation system based on FireRedTTS2, with Whisper auto-transcription and 4-speaker support

![UI Screenshot](https://img.aws.xin/uPic/Firefox%202025-12-14%2017.08.34.png)

## ✨ Features

- 🎙️ **Multi-Speaker Support** - Up to 4 speakers in dialogue
- 🎤 **Whisper Auto-Transcription** - Integrated Whisper Turbo for automatic audio transcription
- 🔊 **Voice Cloning** - Zero-shot voice cloning with reference audio
- 🎲 **Random Voice** - Auto-generate random voices without reference
- 🌍 **Multilingual** - Supports Chinese, English, Japanese, Korean, and more
- 🚀 **One-Click Deploy** - Docker image with all models included
- 🎨 **User-Friendly UI** - Gradio-based web interface

## 🚀 Quick Start

### Option 1: Docker (Recommended)

```bash
# Pull image
docker pull neosun/fireredtts2-allinone:latest

# Run service
docker run -d \
  --name fireredtts2 \
  --gpus all \
  -p 7860:7860 \
  neosun/fireredtts2-allinone:latest

# Access Web UI
open http://localhost:7860
```

### Option 2: From Source

```bash
# Clone repository
git clone https://github.com/neosun100/fireredtts2-dialogue.git
cd fireredtts2-dialogue

# Create environment
conda create -n fireredtts2 python=3.11
conda activate fireredtts2

# Install dependencies
pip install torch==2.7.1 torchvision==0.22.1 torchaudio==2.7.1 --index-url https://download.pytorch.org/whl/cu126
pip install -r requirements.txt
pip install -e .
pip install openai-whisper

# Download models
git lfs install
git clone https://huggingface.co/FireRedTeam/FireRedTTS2 pretrained_models/FireRedTTS2

# Start service
python gradio_demo_whisper.py --pretrained-dir "./pretrained_models/FireRedTTS2"
```

## 📖 Usage

### 1. Input Dialogue Text

Enter dialogue content in the text box, one sentence per line. You can add speaker tags `[S1]`, `[S2]`, `[S3]`, `[S4]`, or leave them out (auto-assigned).

```
[S1]Hello, welcome to FireRedTTS2
[S2]This is an amazing speech synthesis system
[S1]It supports multi-speaker dialogue
[S2]Very powerful
```

### 2. Choose Voice Mode

- **Voice Cloning**: Upload reference audio to clone specific voices
- **Random Voice**: System auto-generates random voices

### 3. Upload Reference Audio (Voice Cloning Mode)

Upload 3-10 seconds of clear voice audio for each speaker:

1. Click "Speaker 1/2/3/4" to expand panel
2. Upload reference audio file
3. Click "🎤 Recognize" button for auto-transcription (or enter manually)

### 4. Generate Speech

Click "🎵 Generate Speech" button, wait for generation to complete, then play or download.

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `PORT` | Service port | 7860 |
| `PRETRAINED_DIR` | Model path | ./pretrained_models/FireRedTTS2 |

### Docker Port Mapping

```bash
docker run -d \
  --name fireredtts2 \
  --gpus all \
  -p 8080:7860 \          # Map to local port 8080
  -e PORT=7860 \
  neosun/fireredtts2-allinone:latest
```

## 🏗️ Tech Stack

- **Core Model**: [FireRedTTS2](https://github.com/FireRedTeam/FireRedTTS2)
- **Speech Recognition**: Whisper Turbo
- **Deep Learning**: PyTorch 2.7.1
- **Web Framework**: Gradio 6.x
- **Containerization**: Docker + NVIDIA CUDA 12.6

## 📊 System Requirements

- **GPU**: NVIDIA GPU with 9GB+ VRAM
- **CUDA**: 12.6+
- **Python**: 3.11
- **Docker**: 20.10+ (optional)

## 🎯 Performance

- **First Load**: 30-60 seconds
- **First Packet Latency**: 140ms (L20 GPU)
- **VRAM Usage**: 9GB (bf16 mode)
- **Supported Languages**: 7 (CN, EN, JP, KR, FR, DE, RU)
- **Max Dialogue Length**: 3 minutes (4 speakers)

## 📝 Changelog

### v1.0.0 (2025-12-14)

- ✅ 4-speaker dialogue generation
- ✅ Whisper Turbo integration
- ✅ Voice cloning and random voice modes
- ✅ Docker all-in-one image
- ✅ User-friendly Gradio Web UI
- ✅ Multilingual support

## 🤝 Contributing

Issues and Pull Requests are welcome!

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 📄 License

This project is licensed under Apache 2.0. See [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [FireRedTTS2](https://github.com/FireRedTeam/FireRedTTS2) - Core TTS model
- [OpenAI Whisper](https://github.com/openai/whisper) - Speech recognition
- [Gradio](https://gradio.app/) - Web UI framework

## ⭐ Star History

[![Star History Chart](https://api.star-history.com/svg?repos=neosun100/fireredtts2-dialogue&type=Date)](https://star-history.com/#neosun100/fireredtts2-dialogue&Date)

## 📱 Follow Us

![WeChat](https://img.aws.xin/uPic/扫码_搜索联合传播样式-标准色版.png)

---

**Made with ❤️ by NeoSun**
