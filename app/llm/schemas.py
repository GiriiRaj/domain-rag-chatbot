# app/llm/schemas.py

from pydantic import BaseModel
from typing import Optional

class LLMResponse(BaseModel):
    answer: str
    model_used: str
    tokens_used: Optional[int] = None