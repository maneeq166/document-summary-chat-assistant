from utils.helpers import validate_extension

from services.processor import (
    process_pdf,
    process_docx,
    process_image
)

from services.chunker import chunking
from services.vector_store import create_vector_store
from services.summarizer import summarize_document

from database.database import save_document

import uuid


async def process_document(file):

    extension = validate_extension(file.filename).lstrip(".")

    if extension == "pdf":
        pages = await process_pdf(file)

    elif extension == "docx":
        pages = await process_docx(file)

    elif extension in ["png", "jpg", "jpeg"]:
        pages = await process_image(file)

    else:
        raise ValueError("Unsupported file type")

    chunks = chunking(pages)

    document_id = str(uuid.uuid4())

    create_vector_store(
        chunks,
        document_id
    )

    summary = await summarize_document(chunks)

    save_document(
        document_id=document_id,
        filename=file.filename,
        summary=summary
    )

    return {
        "document_id": document_id,
        "chunks": len(chunks),
        "summary": summary
    }
