#!/bin/bash

set -e

echo "🔥 FireRedTTS2 启动脚本"
echo "========================"

# 检查 nvidia-docker
if ! command -v nvidia-smi &> /dev/null; then
    echo "❌ 错误: nvidia-smi 未找到，请确保安装了 NVIDIA 驱动"
    exit 1
fi

# 检查端口占用
check_port() {
    local port=$1
    if lsof -Pi :$port -sTCP:LISTEN -t >/dev/null 2>&1; then
        echo "⚠️  警告: 端口 $port 已被占用"
        read -p "是否使用其他端口? (y/n): " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            read -p "请输入新端口: " new_port
            export PORT=$new_port
        else
            exit 1
        fi
    fi
}

# 加载环境变量
if [ -f .env ]; then
    export $(cat .env | grep -v '^#' | xargs)
else
    cp .env.example .env
    export $(cat .env | grep -v '^#' | xargs)
fi

check_port ${PORT:-7860}

# 自动选择最空闲的 GPU
echo "🔍 检测可用 GPU..."
GPU_ID=$(nvidia-smi --query-gpu=index,memory.used --format=csv,noheader,nounits | \
         sort -t',' -k2 -n | head -1 | cut -d',' -f1)
export NVIDIA_VISIBLE_DEVICES=$GPU_ID

echo "✅ 选择 GPU: $GPU_ID"
nvidia-smi -i $GPU_ID --query-gpu=name,memory.total,memory.used --format=csv

# 检查模型文件
if [ ! -d "pretrained_models/FireRedTTS2" ]; then
    echo "⚠️  模型文件未找到，开始下载..."
    git lfs install
    git clone https://huggingface.co/FireRedTeam/FireRedTTS2 pretrained_models/FireRedTTS2
fi

# 启动服务
echo "🚀 启动 FireRedTTS2 服务..."
docker-compose up -d

echo ""
echo "✅ 服务已启动！"
echo "========================"
echo "📱 Web UI:  http://0.0.0.0:${PORT:-7860}"
echo "📚 API 文档: http://0.0.0.0:${PORT:-7860}/docs"
echo "🔧 GPU ID:  $GPU_ID"
echo ""
echo "查看日志: docker-compose logs -f"
echo "停止服务: docker-compose down"
