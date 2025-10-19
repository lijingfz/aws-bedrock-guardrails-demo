#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
列出 AWS Bedrock 中可用的 Inference Profiles
"""

import boto3
from botocore.exceptions import ClientError


def list_inference_profiles(region_name='us-east-1'):
    """列出所有可用的 Inference Profiles"""
    
    print("="*80)
    print("AWS Bedrock Inference Profiles 列表")
    print("="*80)
    
    try:
        client = boto3.client('bedrock', region_name=region_name)
        
        # 列出系统定义的 Inference Profiles
        print("\n正在获取系统 Inference Profiles...")
        response = client.list_inference_profiles()
        
        profiles = response.get('inferenceProfileSummaries', [])
        
        if not profiles:
            print("未找到任何 Inference Profiles")
            return
        
        # 按提供商分组
        anthropic_profiles = [p for p in profiles if 'anthropic' in p.get('inferenceProfileId', '').lower()]
        other_profiles = [p for p in profiles if 'anthropic' not in p.get('inferenceProfileId', '').lower()]
        
        # 显示 Anthropic Profiles
        if anthropic_profiles:
            print(f"\n找到 {len(anthropic_profiles)} 个 Anthropic Inference Profiles:\n")
            
            for i, profile in enumerate(anthropic_profiles, 1):
                profile_id = profile.get('inferenceProfileId', 'N/A')
                profile_name = profile.get('inferenceProfileName', 'N/A')
                profile_type = profile.get('type', 'N/A')
                status = profile.get('status', 'N/A')
                
                print(f"{i}. {profile_name}")
                print(f"   Profile ID: {profile_id}")
                print(f"   类型: {profile_type}")
                print(f"   状态: {status}")
                
                # 显示包含的模型
                if 'models' in profile:
                    print(f"   包含的模型:")
                    for model in profile['models']:
                        print(f"     - {model.get('modelId', 'N/A')}")
                
                print()
        
        # 显示其他提供商的 Profiles
        if other_profiles:
            print("="*80)
            print(f"其他提供商的 Inference Profiles ({len(other_profiles)} 个):\n")
            
            # 按提供商分组
            providers = {}
            for profile in other_profiles:
                profile_id = profile.get('inferenceProfileId', '')
                # 从 profile ID 中提取提供商名称
                provider = profile_id.split('.')[0] if '.' in profile_id else 'Unknown'
                if provider not in providers:
                    providers[provider] = []
                providers[provider].append(profile)
            
            for provider, provider_profiles in sorted(providers.items()):
                print(f"{provider.upper()} ({len(provider_profiles)} 个):")
                for profile in provider_profiles[:3]:
                    print(f"  - {profile.get('inferenceProfileId', 'N/A')}")
                if len(provider_profiles) > 3:
                    print(f"  ... 还有 {len(provider_profiles) - 3} 个")
                print()
        
    except ClientError as e:
        error_code = e.response['Error']['Code']
        error_message = e.response['Error']['Message']
        print(f"\n✗ 错误 [{error_code}]: {error_message}")


if __name__ == "__main__":
    list_inference_profiles()
