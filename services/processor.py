import os
import httpx
from dotenv import load_dotenv
import fitz
from pathlib import Path
from PIL import Image
from io import BytesIO
from docx import Document
import pytesseract
from services.cleaner import clean_text

load_dotenv()

URL = "https://api.ocr.space/parse/image"


async def process_pdf(file):
    pdf_bytes = await file.read()

    extension = Path(file.filename).suffix.lstrip(".")

    doc = fitz.open(
        stream=pdf_bytes,
        filetype=extension
    )

    pages = []

    for page in doc:
        text = page.get_text()

        text = clean_text(text)

        pages.append({
            "page": page.number + 1,
            "text": text
        })

    doc.close()

    return pages



async def process_docx(file):
    file_bytes = await file.read()

    doc = Document(BytesIO(file_bytes))

    paragraphs = []

    for para in doc.paragraphs:
        if para.text.strip():
            paragraphs.append(clean_text(para.text))

    return [{
        "page": 1,
        "text": "\n".join(paragraphs)
    }]



async def process_image(file):
    image_bytes = await file.read()

    files = {
        "file": (file.filename, image_bytes)
    }

    data = {
        "apikey": os.getenv("OCR_SPACE_API_KEY"),
        "language": "eng",
        "isOverlayRequired": False,
        "OCREngine": 2
    }

    async with httpx.AsyncClient(timeout=60) as client:
        response = await client.post(
            URL,
            files=files,
            data=data
        )

    response.raise_for_status()

    result = response.json()

    if result.get("IsErroredOnProcessing"):
        raise Exception(
            result.get("ErrorMessage", "OCR failed")
        )

    parsed_results = result.get("ParsedResults", [])

    text = "\n".join(
        page.get("ParsedText", "")
        for page in parsed_results
    )

    text = clean_text(text)

    return [{
        "page": 1,
        "text": text
    }]
