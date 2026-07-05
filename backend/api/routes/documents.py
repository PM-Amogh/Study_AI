from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List
from pathlib import Path
from services.document_processing.processor_factory import ProcessorFactory
from services.rag.rag_pipeline import RAGPipeline
from config.settings import settings

router = APIRouter()
rag_pipeline = RAGPipeline()

class DocumentInfo:
    def __init__(self, filename: str, doc_type: str, page_count: int, text_preview: str):
        self.filename = filename
        self.doc_type = doc_type
        self.page_count = page_count
        self.text_preview = text_preview

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    try:
        file_path = settings.UPLOAD_DIR / str(file.filename)
        content = await file.read()
        
        if len(content) > settings.MAX_FILE_SIZE_MB * 1024 * 1024:
            raise HTTPException(status_code=413, detail="File too large")
        
        with open(file_path, "wb") as f:
            f.write(content)
        
        processor = ProcessorFactory.get_processor(file.filename)
        doc_info = await processor.process(file_path)
        
        await rag_pipeline.add_document(str(file_path), file.filename)
        
        return {"message": "Document uploaded", "document": doc_info}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/list")
async def list_documents() -> List[dict]:
    files = list(settings.UPLOAD_DIR.glob("*"))
    docs = []
    for f in files:
        if f.suffix.lower() in ['.pdf', '.docx', '.pptx', '.txt']:
            processor = ProcessorFactory.get_processor(f.name)
            info = await processor.get_info(f)
            docs.append(info)
    return docs

@router.delete("/{filename}")
async def delete_document(filename: str):
    file_path = settings.UPLOAD_DIR / filename
    if file_path.exists():
        file_path.unlink()
        await rag_pipeline.remove_document(filename)
        return {"message": "Document deleted"}
    raise HTTPException(status_code=404, detail="Document not found")