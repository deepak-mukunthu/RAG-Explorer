import os
from typing import Optional
from pypdf import PdfReader
from docx import Document as DocxDocument
import markdown
import uuid
from datetime import datetime
from models.schemas import Document


class DocumentLoader:
    """Handles loading and parsing of various document types"""

    SUPPORTED_EXTENSIONS = {'.pdf', '.txt', '.md', '.docx'}

    @staticmethod
    def load_document(file_path: str, filename: str) -> Document:
        """Load a document and return a Document object"""

        file_ext = os.path.splitext(filename)[1].lower()

        if file_ext not in DocumentLoader.SUPPORTED_EXTENSIONS:
            raise ValueError(f"Unsupported file type: {file_ext}")

        content = DocumentLoader._extract_content(file_path, file_ext)
        file_size = os.path.getsize(file_path)

        return Document(
            id=str(uuid.uuid4()),
            filename=filename,
            content=content,
            file_type=file_ext[1:],  # Remove the dot
            upload_date=datetime.now(),
            size_bytes=file_size,
            metadata={}
        )

    @staticmethod
    def _extract_content(file_path: str, file_ext: str) -> str:
        """Extract text content based on file type"""

        if file_ext == '.pdf':
            return DocumentLoader._extract_pdf(file_path)
        elif file_ext == '.txt':
            return DocumentLoader._extract_txt(file_path)
        elif file_ext == '.md':
            return DocumentLoader._extract_markdown(file_path)
        elif file_ext == '.docx':
            return DocumentLoader._extract_docx(file_path)
        else:
            raise ValueError(f"Unsupported file extension: {file_ext}")

    @staticmethod
    def _extract_pdf(file_path: str) -> str:
        """Extract text from PDF"""
        reader = PdfReader(file_path)
        text_parts = []

        for page in reader.pages:
            text = page.extract_text()
            if text:
                text_parts.append(text)

        return "\n\n".join(text_parts)

    @staticmethod
    def _extract_txt(file_path: str) -> str:
        """Extract text from plain text file"""
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()

    @staticmethod
    def _extract_markdown(file_path: str) -> str:
        """Extract text from Markdown file (keeping markdown syntax)"""
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()

    @staticmethod
    def _extract_docx(file_path: str) -> str:
        """Extract text from DOCX file"""
        doc = DocxDocument(file_path)
        text_parts = []

        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                text_parts.append(paragraph.text)

        return "\n\n".join(text_parts)
