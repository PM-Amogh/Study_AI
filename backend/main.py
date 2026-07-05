from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import chat, documents, voice, teaching, visualization
from api.websocket import router as ws_router
from config.settings import settings
from utils.logger import setup_logger

logger = setup_logger(__name__)
app = FastAPI(title="Local AI Study Assistant", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router, prefix="/api/chat", tags=["chat"])
app.include_router(documents.router, prefix="/api/documents", tags=["documents"])
app.include_router(voice.router, prefix="/api/voice", tags=["voice"])
app.include_router(teaching.router, prefix="/api/teaching", tags=["teaching"])
app.include_router(visualization.router, prefix="/api/visualization", tags=["visualization"])
app.include_router(ws_router)

@app.on_event("startup")
async def startup_event():
    logger.info("Starting Local AI Study Assistant")

@app.get("/")
async def root():
    return {"message": "Local AI Study Assistant API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=settings.HOST, port=settings.PORT)