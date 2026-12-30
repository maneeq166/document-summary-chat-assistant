from fastapi import FastAPI
from routes.upload import router as upload_router
from routes.chat import router as chat_router

app = FastAPI()

app.include_router(upload_router,prefix="/upload",tags=["Upload"])
app.include_router(chat_router,prefix="/chat",tags=["Chat"])
