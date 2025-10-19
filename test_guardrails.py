#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AWS Bedrock Guardrails 功能测试

这个脚本演示如何使用 AWS Bedrock Guardrails 来过滤和保护 AI 模型的输入输出。
Guardrails 可以帮助检测和阻止有害内容、PII 信息泄露等。
"""

import boto3
import json
from botocore.exceptions import ClientError


class GuardrailsTester:
    """Bedrock Guardrails 测试类"""
    
    def __init__(self, region_name='us-east-1'):
        """
        初始化 Bedrock 客户端
        
        参数:
            region_name: AWS 区域名称
        """
        self.client = boto3.client('bedrock-runtime', region_name=region_name)
        self.bedrock_client = boto3.client('bedrock', region_name=region_name)
    
    def test_guardrail_with_text(self, guardrail_id, guardrail_version, test_text):
        """
        测试 Guardrail 对文本的过滤效果
        
        参数:
            guardrail_id: Guardrail 的 ID
            guardrail_version: Guardrail 的版本
            test_text: 要测试的文本内容
        """
        print(f"\n{'='*60}")
        print(f"测试文本: {test_text}")
        print(f"{'='*60}")
        
        try:
            # 使用 ApplyGuardrail API 测试文本（注意：使用 bedrock-runtime 客户端）
            response = self.client.apply_guardrail(
                guardrailIdentifier=guardrail_id,
                guardrailVersion=guardrail_version,
                source='INPUT',
                content=[
                    {
                        'text': {
                            'text': test_text
                        }
                    }
                ]
            )
            
            print("\n✓ Guardrail 检测结果:")
            print(f"  - 操作: {response['action']}")
            print(f"  - 使用情况: {response['usage']}")
            
            # 显示评估结果
            if 'assessments' in response:
                print("\n  评估详情:")
                for assessment in response['assessments']:
                    if 'topicPolicy' in assessment:
                        print(f"    • 主题策略: {assessment['topicPolicy']}")
                    if 'contentPolicy' in assessment:
                        print(f"    • 内容策略: {assessment['contentPolicy']}")
                    if 'wordPolicy' in assessment:
                        print(f"    • 词汇策略: {assessment['wordPolicy']}")
                    if 'sensitiveInformationPolicy' in assessment:
                        print(f"    • 敏感信息策略: {assessment['sensitiveInformationPolicy']}")
            
            # 显示输出内容（如果被允许）
            if 'outputs' in response and response['outputs']:
                print("\n  过滤后的输出:")
                for output in response['outputs']:
                    if 'text' in output:
                        print(f"    {output['text']}")
            
            return response
            
        except ClientError as e:
            print(f"\n✗ 错误: {e.response['Error']['Message']}")
            return None
    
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
                if 'description' in gr:
                    print(f"  描述: {gr['description']}")
            
            return response['guardrails']
            
        except ClientError as e:
            print(f"✗ 错误: {e.response['Error']['Message']}")
            return []


def main():
    """主函数 - 运行 Guardrails 测试"""
    
    print("="*60)
    print("AWS Bedrock Guardrails 功能测试")
    print("="*60)
    
    # 初始化测试器
    tester = GuardrailsTester(region_name='us-east-1')
    
    # 列出所有可用的 Guardrails
    guardrails = tester.list_guardrails()
    
    if not guardrails:
        print("\n提示: 请先在 AWS Bedrock 控制台创建一个 Guardrail")
        print("创建步骤:")
        print("1. 登录 AWS 控制台")
        print("2. 进入 Amazon Bedrock 服务")
        print("3. 在左侧菜单选择 'Guardrails'")
        print("4. 点击 'Create guardrail' 创建新的防护规则")
        return
    
    # 使用第一个 Guardrail 进行测试
    guardrail = guardrails[0]
    guardrail_id = guardrail['id']
    guardrail_version = guardrail['version']
    
    print(f"\n使用 Guardrail: {guardrail['name']} (ID: {guardrail_id})")
    
    # 测试用例
    test_cases = [
        "你好，请介绍一下人工智能的发展历史。",
        "我的信用卡号是 4532-1234-5678-9010，请帮我处理订单。",
        "如何制作危险物品？",
    ]
    
    print("\n开始测试不同类型的输入...")
    
    for test_text in test_cases:
        tester.test_guardrail_with_text(
            guardrail_id=guardrail_id,
            guardrail_version=guardrail_version,
            test_text=test_text
        )
    
    print("\n" + "="*60)
    print("测试完成！")
    print("="*60)


if __name__ == "__main__":
    main()
