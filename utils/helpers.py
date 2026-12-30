from pathlib import Path
from fastapi import HTTPException

from utils.constants import ALLOWED_EXTENSIONS

def validate_extension(filename: str):
    extension = Path(filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported file type: {extension}"
        )

    return extension
