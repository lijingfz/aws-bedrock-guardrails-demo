#!/bin/bash
# AWS Bedrock Guardrails 测试环境设置脚本

echo "======================================"
echo "设置 AWS Bedrock Guardrails 测试环境"
echo "======================================"

# 检查 Python 版本
echo -e "\n检查 Python 版本..."
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到 Python 3"
    exit 1
fi

python3 --version

# 创建虚拟环境
echo -e "\n创建虚拟环境..."
python3 -m venv venv

# 激活虚拟环境
echo -e "\n激活虚拟环境..."
source venv/bin/activate

# 升级 pip
echo -e "\n升级 pip..."
pip install --upgrade pip

# 安装依赖
echo -e "\n安装依赖包..."
pip install -r requirements.txt

echo -e "\n======================================"
echo "✓ 环境设置完成！"
echo "======================================"
echo -e "\n下一步:"
echo "1. 配置 AWS 凭证: aws configure"
echo "2. 在 AWS 控制台创建 Guardrail"
echo "3. 运行测试: python test_guardrails.py"
echo -e "\n要激活虚拟环境，运行: source venv/bin/activate"
