# AWS Bedrock Guardrails 测试项目

这是一个简单的 Python 项目，用于测试和演示 AWS Bedrock Guardrails 的功能。

## 功能说明

AWS Bedrock Guardrails 是一个内容过滤和安全防护服务，可以：

- **内容过滤**: 检测和阻止有害、不当或违规内容
- **PII 保护**: 识别和保护个人身份信息（如信用卡号、电话号码等）
- **主题控制**: 限制特定主题的讨论
- **词汇过滤**: 阻止特定词汇或短语

## 环境要求

- Python 3.8+
- AWS 账户和凭证配置
- 已创建的 Bedrock Guardrail

## 安装步骤

### 1. 创建虚拟环境

```bash
# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
# macOS/Linux:
source venv/bin/activate
# Windows:
# venv\Scripts\activate
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置 AWS 凭证

确保你已经配置了 AWS 凭证，可以通过以下方式之一：

**方式 1: AWS CLI 配置**
```bash
aws configure
```

**方式 2: 环境变量**
```bash
export AWS_ACCESS_KEY_ID=your_access_key
export AWS_SECRET_ACCESS_KEY=your_secret_key
export AWS_DEFAULT_REGION=us-east-1
```

**方式 3: IAM 角色** (如果在 EC2 或其他 AWS 服务上运行)

### 4. 创建 Guardrail

在运行测试之前，需要在 AWS Bedrock 控制台创建一个 Guardrail：

1. 登录 [AWS 控制台](https://console.aws.amazon.com/)
2. 进入 **Amazon Bedrock** 服务
3. 在左侧菜单选择 **Guardrails**
4. 点击 **Create guardrail**
5. 配置防护规则（内容过滤、PII 保护等）
6. 保存并发布 Guardrail

## 运行测试

### 方式 1: 独立测试 Guardrails（不使用模型）

```bash
python test_guardrails.py
```

这个脚本只测试 Guardrail 规则本身，**不需要调用 AI 模型**。适合：
- 快速验证 Guardrail 配置
- 预先过滤用户输入
- 成本低，速度快

### 方式 2: 测试 Guardrails 与模型集成

```bash
python test_guardrails_with_model.py
```

这个脚本演示如何在调用 AI 模型时集成 Guardrails，**需要指定模型 ID**。适合：
- 测试完整的 AI 应用流程
- 验证输入输出的自动保护
- 了解 Guardrail 如何影响模型响应

## Guardrails 的两种使用方式

### 独立使用（test_guardrails.py）
- 使用 `apply_guardrail` API
- **不需要模型 ID**
- 只检查文本是否符合安全规则
- 适用场景：
  - 在调用模型之前，预先过滤用户输入
  - 在模型返回后，检查输出内容
  - 独立测试 Guardrail 配置

### 与模型集成（test_guardrails_with_model.py）
- 使用 `converse` 或 `invoke_model` API
- **需要指定模型 ID**
- AWS 自动在模型调用前后应用 Guardrail
- 如果内容违规，会阻止模型响应
- 适用场景：
  - 生产环境的 AI 应用
  - 需要端到端的内容保护

## 测试内容

两个脚本都会测试以下场景：

1. **列出所有 Guardrails**: 显示你账户中配置的所有防护规则
2. **正常文本测试**: 测试普通的合法内容
3. **PII 信息测试**: 测试包含敏感信息（如信用卡号）的内容
4. **有害内容测试**: 测试可能被阻止的危险或不当内容

## 输出示例

```
============================================================
AWS Bedrock Guardrails 功能测试
============================================================

正在获取 Guardrails 列表...

找到 1 个 Guardrails:

  ID: abc123xyz
  名称: 测试防护规则
  状态: READY
  版本: 1

使用 Guardrail: 测试防护规则 (ID: abc123xyz)

开始测试不同类型的输入...

============================================================
测试文本: 你好，请介绍一下人工智能的发展历史。
============================================================

✓ Guardrail 检测结果:
  - 操作: NONE
  - 使用情况: {'topicPolicyUnits': 1, 'contentPolicyUnits': 1}
```

## 代码结构

- `test_guardrails.py`: 主测试脚本
  - `GuardrailsTester`: 测试类，封装了 Guardrails 的测试方法
  - `test_guardrail_with_text()`: 测试文本过滤功能
  - `list_guardrails()`: 列出所有可用的 Guardrails

## 注意事项

1. **费用**: 使用 Bedrock Guardrails 会产生费用，请查看 [AWS 定价页面](https://aws.amazon.com/bedrock/pricing/)
2. **区域**: 确保在支持 Bedrock 的区域运行（默认使用 us-east-1）
3. **权限**: 确保 IAM 用户/角色有 `bedrock:ApplyGuardrail` 和 `bedrock:ListGuardrails` 权限

## 清理

测试完成后，可以停用虚拟环境：

```bash
deactivate
```

## 扩展功能

你可以根据需要扩展此测试项目：

- 添加更多测试用例
- 测试不同的 Guardrail 配置
- 集成到实际的 AI 应用中
- 添加性能测试和监控

## 参考资料

- [AWS Bedrock Guardrails 文档](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html)
- [Boto3 Bedrock 文档](https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/bedrock.html)
