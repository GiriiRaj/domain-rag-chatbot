# ingestion/validator.py

import os
import hashlib

SUPPORTED_FORMATS = [".pdf", ".txt", ".docx"]

def validate_file(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError("File does not exist.")

    ext = os.path.splitext(file_path)[1].lower()
    if ext not in SUPPORTED_FORMATS:
        raise ValueError(f"Unsupported file format: {ext}")

    if os.path.getsize(file_path) == 0:
        raise ValueError("File is empty.")

    return True


def generate_file_hash(file_path):
    hasher = hashlib.md5()
    with open(file_path, "rb") as f:
        hasher.update(f.read())
    return hasher.hexdigest()