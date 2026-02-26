# app/guards/schemas.py

from pydantic import BaseModel
from typing import Optional

class GuardResult(BaseModel):
    is_valid: bool
    final_answer: str
    reason: Optional[str] = None