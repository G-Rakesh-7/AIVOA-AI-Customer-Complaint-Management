"""Small shared helpers that don't belong to any single service."""

ALLOWED_UPLOAD_EXTENSIONS = {".pdf", ".txt"}


def is_allowed_file(filename: str) -> bool:
    return any(filename.lower().endswith(ext) for ext in ALLOWED_UPLOAD_EXTENSIONS)
