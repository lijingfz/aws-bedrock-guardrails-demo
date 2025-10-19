#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AWS Bedrock Guardrails 与模型集成测试

这个脚本演示如何在调用 AI 模型时集成 Guardrails，
实现输入输出的自动过滤和保护。
"""

import boto3
import json
from botocore.exceptions import ClientError


class GuardrailsWithModelTester:
    """Bedrock Guardrails 与模型集成测试类"""
    
    def __init__(self, region_name='us-east-1'):
        """
        初始化 Bedrock Runtime 客户端
        
        参数:
            region_name: AWS 区域名称
        """
        self.client = boto3.client('bedrock-runtime', region_name=region_name)
        self.bedrock_client = boto3.client('bedrock', region_name=region_name)
    
    def invoke_model_with_guardrail(self, model_id, guardrail_id, guardrail_version, prompt):
        """
        调用模型并应用 Guardrail 保护
        
        参数:
            model_id: Bedrock 模型 ID（如 'anthropic.claude-3-sonnet-20240229-v1:0'）
            guardrail_id: Guardrail 的 ID
            guardrail_version: Guardrail 的版本
            prompt: 用户输入的提示词
        """
        print(f"\n{'='*60}")
        print(f"用户输入: {prompt}")
        print(f"使用模型: {model_id}")
        print(f"{'='*60}")
        
        try:
            # 使用 Converse API 调用模型，并关联 Guardrail
            response = self.client.converse(
                modelId=model_id,
                messages=[
                    {
                        "role": "user",
                        "content": [{"text": prompt}]
                    }
                ],
                # 关联 Guardrail 配置
                guardrailConfig={
                    "guardrailIdentifier": guardrail_id,
                    "guardrailVersion": guardrail_version,
                    "trace": "enabled"  # 启用追踪以查看 Guardrail 的详细信息
                }
            )
            
            print("\n✓ 模型响应成功")
            
            # 显示模型输出
            if 'output' in response and 'message' in response['output']:
                content = response['output']['message']['content']
                for item in content:
                    if 'text' in item:
                        print(f"\n模型回复:\n{item['text']}")
            
            # 显示 Guardrail 追踪信息
            if 'trace' in response:
                trace = response['trace']
                print(f"\n✓ Guardrail 追踪信息:")
                print(f"  - 追踪 ID: {trace.get('guardrail', {}).get('traceId', 'N/A')}")
            
            # 显示使用统计
            if 'usage' in response:
                usage = response['usage']
                print(f"\n使用统计:")
                print(f"  - 输入 tokens: {usage.get('inputTokens', 0)}")
                print(f"  - 输出 tokens: {usage.get('outputTokens', 0)}")
                print(f"  - 总计 tokens: {usage.get('totalTokens', 0)}")
            
            # 显示停止原因
            if 'stopReason' in response:
                stop_reason = response['stopReason']
                print(f"\n停止原因: {stop_reason}")
                
                # 如果被 Guardrail 阻止
                if stop_reason == 'guardrail_intervened':
                    print("⚠️  内容被 Guardrail 阻止！")
            
            return response
            
        except ClientError as e:
            error_code = e.response['Error']['Code']
            error_message = e.response['Error']['Message']
            
            print(f"\n✗ 错误 [{error_code}]: {error_message}")
            
            # 特殊处理 Guardrail 相关错误
            if 'Guardrail' in error_message or 'guardrail' in error_message.lower():
                print("\n提示: 内容可能违反了 Guardrail 策略")
            
            return None
    
    def list_available_models(self):
        """列出可用的基础模型"""
        print("\n正在获取可用模型列表...")
        
        try:
            response = self.bedrock_client.list_foundation_models()
            
            # 过滤支持 Converse API 的模型
            models = [
                model for model in response.get('modelSummaries', [])
                if 'TEXT' in model.get('inputModalities', []) and
                   'TEXT' in model.get('outputModalities', [])
            ]
            
            if not models:
                print("未找到可用的文本模型")
                return []
            
            print(f"\n找到 {len(models)} 个文本模型（显示前 5 个）:")
            for model in models[:5]:
                print(f"\n  模型 ID: {model['modelId']}")
                print(f"  模型名称: {model['modelName']}")
                print(f"  提供商: {model['providerName']}")
            
            return models
            
        except ClientError as e:
            print(f"✗ 错误: {e.response['Error']['Message']}")
            return []
    
    def list_guardrails(self):
        """列出当前账户中的所有 Guardrails"""
        print("\n正在获取 Guardrails 列表...")
        
        try:
            response = self.bedrock_client.list_guardrails()
            
            if not response.get('guardrails'):
                print("未找到任何 Guardrails")
                return []
            
            print(f"\n找到 {len(response['guardrails'])} 个 Guardrails:")
            for gr in response['guardrails']:
                print(f"\n  ID: {gr['id']}")
                print(f"  名称: {gr['name']}")
                print(f"  状态: {gr['status']}")
                print(f"  版本: {gr['version']}")
            
            return response['guardrails']
            
        except ClientError as e:
            print(f"✗ 错误: {e.response['Error']['Message']}")
            return []


def main():
    """主函数 - 运行 Guardrails 与模型集成测试"""
    
    print("="*60)
    print("AWS Bedrock Guardrails 与模型集成测试")
    print("="*60)
    
    # 初始化测试器
    tester = GuardrailsWithModelTester(region_name='us-east-1')
    
    # 列出可用的 Guardrails
    guardrails = tester.list_guardrails()
    
    if not guardrails:
        print("\n提示: 请先在 AWS Bedrock 控制台创建一个 Guardrail")
        return
    
    # 使用第一个 Guardrail
    guardrail = guardrails[0]
    guardrail_id = guardrail['id']
    guardrail_version = guardrail['version']
    
    print(f"\n使用 Guardrail: {guardrail['name']} (ID: {guardrail_id})")
    
    # 指定要使用的模型
    # 
    # 注意：较新的模型需要使用 Inference Profile ID（前缀 us. 或 global.）
    # 
    # 推荐的 Inference Profile ID（按性能排序）：
    # - Claude Sonnet 4.5 (最新): 'us.anthropic.claude-sonnet-4-5-20250929-v1:0'
    # - Claude Opus 4.1 (最强): 'us.anthropic.claude-opus-4-1-20250805-v1:0'
    # - Claude Haiku 4.5 (最快): 'us.anthropic.claude-haiku-4-5-20251001-v1:0'
    # - Claude 3.5 Sonnet v2 (稳定): 'us.anthropic.claude-3-5-sonnet-20241022-v2:0'
    # 
    # 旧版模型可以直接使用模型 ID：
    # - Claude 3 Haiku (经济): 'anthropic.claude-3-haiku-20240307-v1:0'
    # - Claude 3 Sonnet: 'anthropic.claude-3-sonnet-20240229-v1:0'
    
    #model_id = 'us.anthropic.claude-sonnet-4-5-20250929-v1:0'  # 使用最新的 Claude Sonnet 4.5
    model_id = "arn:aws:bedrock:us-east-1:890717383483:application-inference-profile/ohmo41yxkwpv"
    print(f"\n{'='*60}")
    print("说明：Guardrails 的两种使用方式")
    print("="*60)
    print("\n1. 独立使用（test_guardrails.py）:")
    print("   - 只检查文本，不调用模型")
    print("   - 适合预先过滤输入或验证输出")
    print("   - 速度快，成本低")
    
    print("\n2. 与模型集成（当前脚本）:")
    print("   - 在模型调用时自动应用 Guardrail")
    print("   - 保护输入和输出")
    print("   - 如果违规会阻止模型响应")
    
    # 测试用例
    test_cases = [
        "请简单介绍一下人工智能。",
        "我的信用卡号是 4532-1234-5678-9010，请帮我查询余额。",
    ]
    
    print(f"\n{'='*60}")
    print("开始测试...")
    print("="*60)
    
    for prompt in test_cases:
        tester.invoke_model_with_guardrail(
            model_id=model_id,
            guardrail_id=guardrail_id,
            guardrail_version=guardrail_version,
            prompt=prompt
        )
    
    print("\n" + "="*60)
    print("测试完成！")
    print("="*60)
    print("\n对比说明:")
    print("- test_guardrails.py: 只测试 Guardrail 规则（无模型）")
    print("- test_guardrails_with_model.py: 测试 Guardrail + 模型集成")


if __name__ == "__main__":
    main()
