"""
Extracts plain text out of an uploaded file. Per the assignment
("production-grade OCR or document parsing is not required"), this handles
.txt directly and .pdf via basic text extraction — no OCR, no scanned-image
handling.
"""

from pypdf import PdfReader
import io


def extract_text(filename: str, file_bytes: bytes) -> str:
    """Given a filename + raw bytes, return plain text content."""
    if filename.lower().endswith(".pdf"):
        reader = PdfReader(io.BytesIO(file_bytes))
        return "\n".join(page.extract_text() or "" for page in reader.pages)

    # .txt and anything else: decode as plain text
    return file_bytes.decode("utf-8", errors="ignore")
