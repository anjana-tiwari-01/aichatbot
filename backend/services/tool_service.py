def get_tools():

    return [
        {
            "name": "Qwen",
            "type": "LLM",
            "provider": "Alibaba Cloud",
            "available": True
        },
        {
            "name": "Google Gemini",
            "type": "LLM",
            "provider": "Google",
            "available": True
        },
        {
            "name": "Claude",
            "type": "LLM",
            "provider": "Anthropic",
            "available": True
        },
        {
            "name": "n8n",
            "type": "Automation",
            "provider": "n8n",
            "available": True
        }
    ]