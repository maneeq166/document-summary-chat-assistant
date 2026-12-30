from fastapi import UploadFile, File, APIRouter, HTTPException
from services.extractor import process_document

router = APIRouter()

@router.post("/")
async def upload(file: UploadFile = File(...)):
    try:
        return await process_document(file)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
