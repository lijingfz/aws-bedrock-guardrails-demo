#!/bin/bash
# Git 仓库设置和提交脚本

echo "======================================"
echo "Git 仓库设置向导"
echo "======================================"

# 检查是否已经是 git 仓库
if [ -d ".git" ]; then
    echo "✓ 当前目录已经是 Git 仓库"
else
    echo "初始化 Git 仓库..."
    git init
    echo "✓ Git 仓库初始化完成"
fi

# 创建 .gitignore
echo ""
echo "创建 .gitignore 文件..."
cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
ENV/

# AWS 凭证（重要！）
.aws/
*.pem
*.key

# IDE
.vscode/
.idea/
*.swp
*.swo

# 操作系统
.DS_Store
Thumbs.db

# 测试和临时文件
*.log
.pytest_cache/
.coverage
htmlcov/
EOF

echo "✓ .gitignore 创建完成"

# 添加所有文件
echo ""
echo "添加文件到 Git..."
git add .
echo "✓ 文件已添加"

# 提交
echo ""
echo "创建初始提交..."
git commit -m "初始提交: AWS Bedrock Guardrails 测试项目

- 添加 Guardrails 独立测试脚本
- 添加 Guardrails 与模型集成测试
- 添加自定义 Inference Profile 测试
- 添加模型和 Profile 列表工具
- 包含完整的中文文档"

echo "✓ 提交完成"

echo ""
echo "======================================"
echo "下一步操作："
echo "======================================"
echo ""
echo "1. 在 GitHub 上创建一个新仓库"
echo "   访问: https://github.com/new"
echo ""
echo "2. 不要初始化 README、.gitignore 或 license"
echo ""
echo "3. 创建后，运行以下命令（替换为你的仓库 URL）："
echo ""
echo "   git remote add origin https://github.com/你的用户名/仓库名.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "4. 如果需要认证，Git 会提示你输入用户名和密码/token"
echo "   - 用户名: 你的 GitHub 用户名"
echo "   - 密码: 使用 Personal Access Token（不是你的 GitHub 密码）"
echo ""
echo "======================================"
echo "安全提示："
echo "======================================"
echo "- 永远不要在代码或对话中暴露 token"
echo "- 使用 Git credential helper 来安全存储凭证"
echo "- 定期轮换你的 access tokens"
echo ""
