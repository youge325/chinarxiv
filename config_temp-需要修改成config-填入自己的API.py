API_KEY = 'ollama'
BASE_URL = 'http://localhost:11434'
LLM_MODEL = 'gemma3'

# 回退模型列表：当主模型翻译质量不足时，按顺序尝试以下模型
# 每项格式：{"api_key": "...", "base_url": "...", "model": "..."}
# 示例：本地其他 ollama 模型 → 云端 API 模型
FALLBACK_MODELS = [
    # 本地更强的 ollama 模型（如有）
    {"api_key": "ollama", "base_url": "http://localhost:11434", "model": "ministral-3"},

    # 云端 OpenAI 兼容 API（按需填写）
    {
      "api_key": "", 
      "base_url": "", 
      "model": "default"
    },
    # {"api_key": "sk-xxx", "base_url": "https://api.deepseek.com", "model": "deepseek-chat"},
]