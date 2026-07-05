from pptx import Presentation
from pathlib import Path
from typing import Dict, Any
from .base_processor import BaseProcessor

class PPTXProcessor(BaseProcessor):
    async def process(self, file_path: Path) -> Dict[str, Any]:
        text = await self.extract_text(file_path)
        prs = Presentation(file_path)
        return {
            "filename": file_path.name,
            "doc_type": "pptx",
            "text": text,
            "page_count": len(prs.slides)
        }
    
    async def extract_text(self, file_path: Path) -> str:
        prs = Presentation(file_path)
        text_parts = []
        for slide in prs.slides:
            for shape in slide.shapes:
                if hasattr(shape, "text"):
                    text_parts.append(shape.text)
        return "\n".join(text_parts)
    
    async def get_info(self, file_path: Path) -> Dict[str, Any]:
        prs = Presentation(file_path)
        preview = ""
        if prs.slides:
            for shape in prs.slides[0].shapes:
                if hasattr(shape, "text"):
                    preview += shape.text[:200]
        return {
            "filename": file_path.name,
            "doc_type": "pptx",
            "page_count": len(prs.slides),
            "text_preview": preview[:500]
        }