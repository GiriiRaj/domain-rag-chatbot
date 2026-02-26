from typing import List
from .schemas import Chunk
from .strategy import ChunkingStrategy


class TextChunker:
    def __init__(self, strategy: ChunkingStrategy):
        self.strategy = strategy

    def chunk_text(self, text: str, document_id: str, metadata: dict) -> List[Chunk]:
        if not text.strip():
            return []

        return self.strategy.chunk(text, document_id, metadata)