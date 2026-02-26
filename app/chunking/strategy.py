from abc import ABC, abstractmethod
from typing import List
from .schemas import Chunk
import uuid


class ChunkingStrategy(ABC):
    """
    Base interface for all chunking strategies.
    Every strategy must implement the chunk() method.
    """

    @abstractmethod
    def chunk(
        self,
        text: str,
        document_id: str,
        metadata: dict
    ) -> List[Chunk]:
        pass


# ============================================================
# 1️⃣ Fixed Size Chunking (with overlap)
# ============================================================

class FixedSizeChunking(ChunkingStrategy):
    """
    Splits text into fixed-size character chunks
    with configurable overlap.
    """

    def __init__(self, chunk_size: int = 500, overlap: int = 100):
        if overlap >= chunk_size:
            raise ValueError("Overlap must be smaller than chunk_size.")

        self.chunk_size = chunk_size
        self.overlap = overlap

    def chunk(
        self,
        text: str,
        document_id: str,
        metadata: dict
    ) -> List[Chunk]:

        if not text or not text.strip():
            return []

        chunks: List[Chunk] = []
        start = 0
        text_length = len(text)

        while start < text_length:
            end = start + self.chunk_size
            chunk_text = text[start:end]

            if not chunk_text.strip():
                break

            chunks.append(
                Chunk(
                    chunk_id=str(uuid.uuid4()),
                    document_id=document_id,
                    content=chunk_text.strip(),
                    metadata=metadata
                )
            )

            start += self.chunk_size - self.overlap

        return chunks


# ============================================================
# 2️⃣ Recursive Paragraph-Based Chunking
# ============================================================

class RecursiveChunking(ChunkingStrategy):
    """
    Attempts to preserve semantic structure by:
    - Splitting by paragraphs first
    - Combining paragraphs until size limit
    - Falling back to fixed slicing if paragraph is too large
    """

    def __init__(self, chunk_size: int = 500):
        self.chunk_size = chunk_size

    def chunk(
        self,
        text: str,
        document_id: str,
        metadata: dict
    ) -> List[Chunk]:

        if not text or not text.strip():
            return []

        paragraphs = text.split("\n\n")
        chunks: List[Chunk] = []
        buffer = ""

        for para in paragraphs:

            para = para.strip()
            if not para:
                continue

            # If single paragraph is too large → fallback slicing
            if len(para) > self.chunk_size:
                chunks.extend(
                    self._slice_large_paragraph(
                        para,
                        document_id,
                        metadata
                    )
                )
                continue

            # If adding paragraph stays within size
            if len(buffer) + len(para) <= self.chunk_size:
                buffer += para + "\n\n"
            else:
                # Flush buffer
                if buffer.strip():
                    chunks.append(
                        Chunk(
                            chunk_id=str(uuid.uuid4()),
                            document_id=document_id,
                            content=buffer.strip(),
                            metadata=metadata
                        )
                    )
                buffer = para + "\n\n"

        # Flush remaining buffer
        if buffer.strip():
            chunks.append(
                Chunk(
                    chunk_id=str(uuid.uuid4()),
                    document_id=document_id,
                    content=buffer.strip(),
                    metadata=metadata
                )
            )

        return chunks

    def _slice_large_paragraph(
        self,
        paragraph: str,
        document_id: str,
        metadata: dict
    ) -> List[Chunk]:
        """
        Fallback for very large paragraphs.
        Uses simple fixed slicing without overlap.
        """

        chunks: List[Chunk] = []
        start = 0
        length = len(paragraph)

        while start < length:
            end = start + self.chunk_size
            slice_text = paragraph[start:end]

            chunks.append(
                Chunk(
                    chunk_id=str(uuid.uuid4()),
                    document_id=document_id,
                    content=slice_text.strip(),
                    metadata=metadata
                )
            )

            start += self.chunk_size

        return chunks