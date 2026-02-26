# app/ingestion/schemas.py

from dataclasses import dataclass
from typing import Optional


@dataclass
class Document:
    """
    Represents a fully loaded and cleaned document.
    """
    file_name: str
    file_hash: str
    text: str


@dataclass
class Chunk:
    """
    Represents a chunk of a document after splitting.
    """
    chunk_id: str
    file_name: str
    file_hash: str
    content: str