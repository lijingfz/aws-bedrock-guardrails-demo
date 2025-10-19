#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
列出 AWS Bedrock 中可用的模型
"""

import boto3
from botocore.exceptions import ClientError


def list_anthropic_models(region_name='us-east-1'):
    """列出所有可用的 Anthropic 模型"""
    
    print("="*80)
    print("AWS Bedrock 可用模型列表")
    print("="*80)
    
    try:
        client = boto3.client('bedrock', region_name=region_name)
        response = client.list_foundation_models()
        
        # 过滤 Anthropic 模型
        anthropic_models = [
            model for model in response.get('modelSummaries', [])
            if model.get('providerName', '').lower() == 'anthropic'
        ]
        
        if not anthropic_models:
            print("\n未找到 Anthropic 模型")
            print("\n提示: 你可能需要在 AWS Bedrock 控制台中请求访问权限")
            return
        
        print(f"\n找到 {len(anthropic_models)} 个 Anthropic 模型:\n")
        
        for i, model in enumerate(anthropic_models, 1):
            print(f"{i}. {model['modelName']}")
            print(f"   模型 ID: {model['modelId']}")
            print(f"   提供商: {model['providerName']}")
            print(f"   输入模式: {', '.join(model.get('inputModalities', []))}")
            print(f"   输出模式: {', '.join(model.get('outputModalities', []))}")
            
            if 'responseStreamingSupported' in model:
                streaming = "支持" if model['responseStreamingSupported'] else "不支持"
                print(f"   流式响应: {streaming}")
            
            if 'customizationsSupported' in model:
                print(f"   支持定制: {', '.join(model['customizationsSupported']) if model['customizationsSupported'] else '无'}")
            
            print()
        
        # 显示所有模型（包括其他提供商）
        all_models = response.get('modelSummaries', [])
        other_providers = set(model.get('providerName', '') for model in all_models if model.get('providerName', '').lower() != 'anthropic')
        
        if other_providers:
            print("="*80)
            print(f"其他可用的模型提供商: {', '.join(sorted(other_providers))}")
            print("="*80)
            
            for provider in sorted(other_providers):
                provider_models = [m for m in all_models if m.get('providerName', '') == provider]
                print(f"\n{provider} ({len(provider_models)} 个模型):")
                for model in provider_models[:3]:  # 只显示前3个
                    print(f"  - {model['modelId']}")
                if len(provider_models) > 3:
                    print(f"  ... 还有 {len(provider_models) - 3} 个模型")
        
    except ClientError as e:
        error_code = e.response['Error']['Code']
        error_message = e.response['Error']['Message']
        print(f"\n✗ 错误 [{error_code}]: {error_message}")
        
        if error_code == 'AccessDeniedException':
            print("\n提示: 请确保你的 AWS 凭证有访问 Bedrock 的权限")
        elif error_code == 'UnrecognizedClientException':
            print("\n提示: 请检查你的 AWS 凭证配置")


if __name__ == "__main__":
    list_anthropic_models()
