from pathlib import Path
from typing import Dict, Any
from .base_processor import BaseProcessor

class TextProcessor(BaseProcessor):
    async def process(self, file_path: Path) -> Dict[str, Any]:
        text = await self.extract_text(file_path)
        lines = text.split("\n")
        return {
            "filename": file_path.name,
            "doc_type": "txt",
            "text": text,
            "page_count": len(lines)
        }
    
    async def extract_text(self, file_path: Path) -> str:
        return file_path.read_text(encoding="utf-8")
    
    async def get_info(self, file_path: Path) -> Dict[str, Any]:
        content = file_path.read_text(encoding="utf-8")
        return {
            "filename": file_path.name,
            "doc_type": "txt",
            "page_count": len(content.split("\n")),
            "text_preview": content[:500]
        }