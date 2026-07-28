"""
Upload endpoint — accepts a file, extracts plain text from it, returns that
text. The frontend then either shows it for review or sends it straight to
/analyze. Kept deliberately separate from the AI endpoint: uploading a file
and analyzing text are two different responsibilities, even though the UI
often does them back-to-back.
"""

import logging
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.pdf_service import extract_text
from app.utils.helpers import is_allowed_file

logger = logging.getLogger(__name__)
router = APIRouter()

MAX_FILE_SIZE_MB = 10


@router.post("/upload")
async def upload_complaint_file(file: UploadFile = File(...)):
    if not is_allowed_file(file.filename):
        raise HTTPException(status_code=400, detail="Only .pdf and .txt files are supported.")

    contents = await file.read()
    if len(contents) > MAX_FILE_SIZE_MB * 1024 * 1024:
        raise HTTPException(status_code=400, detail=f"File exceeds {MAX_FILE_SIZE_MB}MB limit.")

    try:
        text = extract_text(file.filename, contents)
    except Exception as e:
        logger.error(f"Text extraction failed for {file.filename}: {e}")
        raise HTTPException(status_code=422, detail="Could not extract text from this file.")

    if not text.strip():
        raise HTTPException(status_code=422, detail="No readable text found in file.")

    return {"filename": file.filename, "raw_text": text}
