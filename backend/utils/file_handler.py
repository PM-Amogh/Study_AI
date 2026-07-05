import aiofiles
from pathlib import Path

async def save_file(content: bytes, file_path: Path):
    async with aiofiles.open(file_path, "wb") as f:
        await f.write(content)

async def read_file(file_path: Path) -> bytes:
    async with aiofiles.open(file_path, "rb") as f:
        return await f.read()

def get_file_extension(filename: str) -> str:
    return Path(filename).suffix.lower()

def is_allowed_extension(filename: str) -> bool:
    allowed = [".pdf", ".docx", ".pptx", ".txt", ".md"]
    return get_file_extension(filename) in allowed