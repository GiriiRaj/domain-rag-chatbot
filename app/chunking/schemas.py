from dataclasses import dataclass
from typing import Dict

@dataclass
class Chunk:
    chunk_id: str
    document_id: str
    content: str
    metadata: Dict