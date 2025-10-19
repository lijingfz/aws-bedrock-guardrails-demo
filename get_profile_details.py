#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
获取特定 Inference Profile 的详细信息
"""

import boto3
import json
from botocore.exceptions import ClientError


def get_inference_profile_details(profile_id, region_name='us-east-1'):
    """获取 Inference Profile 的详细信息"""
    
    print("="*80)
    print(f"Inference Profile 详细信息")
    print("="*80)
    print(f"\nProfile ID: {profile_id}")
    print(f"区域: {region_name}\n")
    
    try:
        client = boto3.client('bedrock', region_name=region_name)
        
        # 获取 Profile 详细信息
        response = client.get_inference_profile(
            inferenceProfileIdentifier=profile_id
        )
        
        print("✓ 成功获取 Profile 信息\n")
        print("="*80)
        
        # 基本信息
        print("基本信息:")
        print(f"  Profile ID: {response.get('inferenceProfileId', 'N/A')}")
        print(f"  Profile ARN: {response.get('inferenceProfileArn', 'N/A')}")
        print(f"  Profile 名称: {response.get('inferenceProfileName', 'N/A')}")
        print(f"  类型: {response.get('type', 'N/A')}")
        print(f"  状态: {response.get('status', 'N/A')}")
        
        if 'description' in response:
            print(f"  描述: {response['description']}")
        
        # 模型信息
        if 'models' in response:
            print("\n包含的模型:")
            for i, model in enumerate(response['models'], 1):
                print(f"\n  模型 {i}:")
                print(f"    模型 ARN: {model.get('modelArn', 'N/A')}")
        
        # 创建时间
        if 'createdAt' in response:
            print(f"\n创建时间: {response['createdAt']}")
        
        if 'updatedAt' in response:
            print(f"更新时间: {response['updatedAt']}")
        
        print("\n" + "="*80)
        print("使用方法:")
        print("="*80)
        print(f"\n在代码中使用此 Profile ID:")
        print(f"  model_id = '{profile_id}'")
        print(f"\n或使用 ARN:")
        print(f"  model_id = '{response.get('inferenceProfileArn', 'N/A')}'")
        
        return response
        
    except ClientError as e:
        error_code = e.response['Error']['Code']
        error_message = e.response['Error']['Message']
        print(f"\n✗ 错误 [{error_code}]: {error_message}")
        
        if error_code == 'ResourceNotFoundException':
            print("\n提示: Profile ID 不存在或不在当前区域")
            print("请检查:")
            print("  1. Profile ID 是否正确")
            print("  2. 是否在正确的 AWS 区域")
            print("  3. Profile 是否已经创建成功")
        
        return None


if __name__ == "__main__":
    # 你的自定义 Inference Profile ID
    profile_id = "ohmo41yxkwpv"
    
    get_inference_profile_details(profile_id, region_name='us-east-1')
