from docx import Document
from pathlib import Path
from typing import Dict, Any
from .base_processor import BaseProcessor

class DOCXProcessor(BaseProcessor):
    async def process(self, file_path: Path) -> Dict[str, Any]:
        text = await self.extract_text(file_path)
        doc = Document(file_path)
        return {
            "filename": file_path.name,
            "doc_type": "docx",
            "text": text,
            "page_count": len(doc.paragraphs)
        }
    
    async def extract_text(self, file_path: Path) -> str:
        doc = Document(file_path)
        return "\n".join([p.text for p in doc.paragraphs])
    
    async def get_info(self, file_path: Path) -> Dict[str, Any]:
        doc = Document(file_path)
        preview = "\n".join([p.text for p in doc.paragraphs[:5]])[:500]
        return {
            "filename": file_path.name,
            "doc_type": "docx",
            "page_count": len(doc.paragraphs),
            "text_preview": preview
        }