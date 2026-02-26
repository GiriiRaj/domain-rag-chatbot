# app/retrieval/schemas.py

from pydantic import BaseModel
from typing import Optional, List, Dict

class RetrievedChunk(BaseModel):
    text: str
    score: Optional[float] = None
    metadata: Dict

class RetrievalResult(BaseModel):
    query: str
    chunks: List[RetrievedChunk]