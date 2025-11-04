# check_config.py
import yaml
import os

try:
    with open('config_deepseek.yaml', 'r') as f:
        config = yaml.safe_load(f)
    
    print("配置文件读取成功！")
    print("LLM类型:", config.get('llm', {}).get('type'))
    print("模型:", config.get('llm', {}).get('models', {}).get('openrouter'))
    
    api_key = config.get('llm', {}).get('api_keys', {}).get('openrouter')
    if api_key:
        print("API密钥存在（已隐藏）:", api_key[:10] + "..." if len(api_key) > 10 else "***")
    else:
        print("API密钥为空或不存在")
        
except Exception as e:
    print("配置文件读取失败:", str(e))