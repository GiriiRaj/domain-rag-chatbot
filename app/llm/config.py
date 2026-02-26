# app/llm/config.py

MODEL_NAME = "models/gemini-2.5-flash"
TEMPERATURE = 0.2   # Critical for RAG — avoid hallucination
MAX_TOKENS = 512
TOP_P = 0.9