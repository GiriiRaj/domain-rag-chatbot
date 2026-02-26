# ingestion/loader.py

import os
from app.ingestion.validator import validate_file, generate_file_hash
from app.ingestion.parser import parse_pdf, parse_txt, parse_docx
from app.ingestion.cleaner import clean_text

class DocumentLoader:

    def load(self, file_path):
        validate_file(file_path)

        file_hash = generate_file_hash(file_path)
        ext = os.path.splitext(file_path)[1].lower()

        if ext == ".pdf":
            raw_text = parse_pdf(file_path)
        elif ext == ".txt":
            raw_text = parse_txt(file_path)
        elif ext == ".docx":
            raw_text = parse_docx(file_path)
        else:
            raise ValueError("Unsupported file type.")

        if not raw_text.strip():
            raise ValueError("No extractable text found.")

        cleaned_text = clean_text(raw_text)

        return {
            "file_name": os.path.basename(file_path),
            "file_hash": file_hash,
            "text": cleaned_text
        }