#!/bin/bash

echo "🔍 FireRedTTS2 部署文件验证"
echo "============================"

check_file() {
    if [ -f "$1" ]; then
        echo "✅ $1"
        return 0
    else
        echo "❌ $1 (缺失)"
        return 1
    fi
}

check_executable() {
    if [ -x "$1" ]; then
        echo "✅ $1 (可执行)"
        return 0
    else
        echo "⚠️  $1 (不可执行)"
        return 1
    fi
}

echo ""
echo "📋 核心文件检查"
echo "----------------"
check_file "Dockerfile"
check_file "docker-compose.yml"
check_file ".env.example"
check_file ".dockerignore"

echo ""
echo "📋 应用文件检查"
echo "----------------"
check_file "app.py"
check_file "gradio_ui.py"
check_file "gpu_manager.py"
check_file "mcp_server.py"
check_file "mcp_config.json"

echo ""
echo "📋 脚本文件检查"
echo "----------------"
check_executable "start.sh"
check_executable "test_deployment.sh"
check_executable "mcp_server.py"

echo ""
echo "📋 文档文件检查"
echo "----------------"
check_file "QUICK_START.md"
check_file "DOCKER_DEPLOYMENT.md"
check_file "MCP_GUIDE.md"
check_file "PROJECT_STRUCTURE.md"
check_file "DEPLOYMENT_SUMMARY.md"

echo ""
echo "📋 目录结构检查"
echo "----------------"
[ -d "outputs/uploads" ] && echo "✅ outputs/uploads" || echo "❌ outputs/uploads"
[ -d "outputs/generated" ] && echo "✅ outputs/generated" || echo "❌ outputs/generated"
[ -d "pretrained_models" ] && echo "✅ pretrained_models" || echo "⚠️  pretrained_models (需要下载)"

echo ""
echo "📋 依赖检查"
echo "----------------"
if grep -q "flask" requirements.txt; then
    echo "✅ Flask 依赖已添加"
else
    echo "❌ Flask 依赖缺失"
fi

if grep -q "fastmcp" requirements.txt; then
    echo "✅ FastMCP 依赖已添加"
else
    echo "❌ FastMCP 依赖缺失"
fi

echo ""
echo "============================"
echo "验证完成！"
