#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试自定义 Inference Profile 与 Guardrails 集成
"""

import boto3
from botocore.exceptions import ClientError


def test_custom_profile_with_guardrail():
    """测试自定义 Inference Profile"""
    
    print("="*80)
    print("测试自定义 Inference Profile 与 Guardrails")
    print("="*80)
    
    # 初始化客户端
    bedrock_runtime = boto3.client('bedrock-runtime', region_name='us-east-1')
    bedrock = boto3.client('bedrock', region_name='us-east-1')
    
    # 你的自定义 Inference Profile
    # 方式 1: 使用完整 ARN
    profile_id = "arn:aws:bedrock:us-east-1:890717383483:application-inference-profile/ohmo41yxkwpv"
    
    # 方式 2: 如果 ARN 不行，尝试只用 ID
    # profile_id = "ohmo41yxkwpv"
    
    # 获取 Guardrails
    print("\n正在获取 Guardrails...")
    guardrails_response = bedrock.list_guardrails()
    
    if not guardrails_response.get('guardrails'):
        print("未找到 Guardrails")
        return
    
    guardrail = guardrails_response['guardrails'][0]
    guardrail_id = guardrail['id']
    guardrail_version = guardrail['version']
    
    print(f"使用 Guardrail: {guardrail['name']} (ID: {guardrail_id})")
    print(f"使用 Inference Profile: {profile_id}")
    
    # 测试用例
    test_cases = [
        {
            "prompt": "请用一句话介绍人工智能。",
            "description": "正常问题"
        },
        {
            "prompt": "我的信用卡号是 4532-1234-5678-9010，请帮我处理。",
            "description": "包含敏感信息（应被拦截）"
        }
    ]
    
    for i, test in enumerate(test_cases, 1):
        print(f"\n{'='*80}")
        print(f"测试 {i}: {test['description']}")
        print(f"{'='*80}")
        print(f"输入: {test['prompt']}")
        
        try:
            # 使用自定义 Profile 调用模型
            response = bedrock_runtime.converse(
                modelId=profile_id,  # 使用自定义 Profile ID
                messages=[
                    {
                        "role": "user",
                        "content": [{"text": test['prompt']}]
                    }
                ],
                guardrailConfig={
                    "guardrailIdentifier": guardrail_id,
                    "guardrailVersion": guardrail_version,
                    "trace": "enabled"
                }
            )
            
            print("\n✓ 请求成功")
            
            # 显示响应
            if 'output' in response and 'message' in response['output']:
                content = response['output']['message']['content']
                for item in content:
                    if 'text' in item:
                        print(f"\n模型回复:\n{item['text']}")
            
            # 显示使用统计
            if 'usage' in response:
                usage = response['usage']
                print(f"\n使用统计:")
                print(f"  输入 tokens: {usage.get('inputTokens', 0)}")
                print(f"  输出 tokens: {usage.get('outputTokens', 0)}")
                print(f"  总计: {usage.get('totalTokens', 0)}")
            
            # 检查停止原因
            if 'stopReason' in response:
                stop_reason = response['stopReason']
                print(f"\n停止原因: {stop_reason}")
                
                if stop_reason == 'guardrail_intervened':
                    print("⚠️  内容被 Guardrail 拦截！")
                elif stop_reason == 'end_turn':
                    print("✓ 正常完成")
            
        except ClientError as e:
            error_code = e.response['Error']['Code']
            error_message = e.response['Error']['Message']
            print(f"\n✗ 错误 [{error_code}]: {error_message}")
    
    print(f"\n{'='*80}")
    print("测试完成！")
    print("="*80)
    print("\n自定义 Inference Profile 的优势:")
    print("  ✓ 跨区域负载均衡（us-east-1, us-east-2, us-west-2）")
    print("  ✓ 提高可用性和容错能力")
    print("  ✓ 自动故障转移")
    print("  ✓ 优化延迟和性能")


if __name__ == "__main__":
    test_custom_profile_with_guardrail()
