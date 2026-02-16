import os
import uuid

from PyPDF2 import PdfReader
from fastapi import UploadFile

from config import UPLOAD_DIR


async def extract_text_from_pdf(file: UploadFile) -> str:
    """
    Extract all text content from an uploaded PDF resume.
    """
    # Save file temporarily to read it
    temp_path = os.path.join(UPLOAD_DIR, f"temp_{uuid.uuid4().hex}.pdf")
    try:
        content = await file.read()
        with open(temp_path, "wb") as f:
            f.write(content)

        reader = PdfReader(temp_path)
        text_parts = []
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text_parts.append(page_text)

        return "\n".join(text_parts)
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)


async def save_resume(file: UploadFile) -> str:
    """
    Save the uploaded resume PDF to the uploads directory.
    Returns the path to the saved file.
    """
    # Reset file pointer since we may have already read it
    await file.seek(0)

    filename = f"resume_{uuid.uuid4().hex}.pdf"
    save_path = os.path.join(UPLOAD_DIR, filename)
    content = await file.read()
    with open(save_path, "wb") as f:
        f.write(content)

    return save_path
