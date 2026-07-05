from pypdf import PdfReader
from pathlib import Path
from typing import Dict, Any
from .base_processor import BaseProcessor

class PDFProcessor(BaseProcessor):
    async def process(self, file_path: Path) -> Dict[str, Any]:
        text = await self.extract_text(file_path)
        return {
            "filename": file_path.name,
            "doc_type": "pdf",
            "text": text,
            "page_count": len(PdfReader(file_path).pages)
        }
    
    async def extract_text(self, file_path: Path) -> str:
        reader = PdfReader(file_path)
        text = "\n".join([page.extract_text() for page in reader.pages])
        return text
    
    async def get_info(self, file_path: Path) -> Dict[str, Any]:
        reader = PdfReader(file_path)
        text = reader.pages[0].extract_text()[:500]
        return {
            "filename": file_path.name,
            "doc_type": "pdf",
            "page_count": len(reader.pages),
            "text_preview": text
        }