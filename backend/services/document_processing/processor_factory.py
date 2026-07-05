from pathlib import Path
from .pdf_processor import PDFProcessor
from .docx_processor import DOCXProcessor
from .pptx_processor import PPTXProcessor
from .text_processor import TextProcessor

class ProcessorFactory:
    _processors = {
        ".pdf": PDFProcessor,
        ".docx": DOCXProcessor,
        ".pptx": PPTXProcessor,
        ".txt": TextProcessor,
    }

    @classmethod
    def get_processor(cls, filename: str):
        ext = Path(filename).suffix.lower()
        processor_class = cls._processors.get(ext, TextProcessor)
        return processor_class()

    @classmethod
    def register_processor(cls, extension: str, processor_class):
        cls._processors[extension] = processor_class