from abc import ABC, abstractmethod
from pathlib import Path
from typing import Dict, Any

class BaseProcessor(ABC):
    @abstractmethod
    async def process(self, file_path: Path) -> Dict[str, Any]:
        pass
    
    @abstractmethod
    async def extract_text(self, file_path: Path) -> str:
        pass
    
    @abstractmethod
    async def get_info(self, file_path: Path) -> Dict[str, Any]:
        pass