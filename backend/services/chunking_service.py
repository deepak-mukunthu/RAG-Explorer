from typing import List
import re
import uuid
from langchain.text_splitter import (
    RecursiveCharacterTextSplitter,
    CharacterTextSplitter,
    SentenceTransformersTokenTextSplitter
)
from models.schemas import ChunkingConfig, ChunkingStrategy, Chunk, Document


class ChunkingService:
    """Handles document chunking with various strategies"""

    @staticmethod
    def chunk_document(document: Document, config: ChunkingConfig) -> List[Chunk]:
        """Chunk a document based on the specified strategy"""

        if config.strategy == ChunkingStrategy.FIXED_SIZE:
            return ChunkingService._chunk_fixed_size(document, config)
        elif config.strategy == ChunkingStrategy.RECURSIVE:
            return ChunkingService._chunk_recursive(document, config)
        elif config.strategy == ChunkingStrategy.SEMANTIC:
            return ChunkingService._chunk_semantic(document, config)
        elif config.strategy == ChunkingStrategy.SENTENCE:
            return ChunkingService._chunk_sentence(document, config)
        else:
            raise ValueError(f"Unknown chunking strategy: {config.strategy}")

    @staticmethod
    def _chunk_fixed_size(document: Document, config: ChunkingConfig) -> List[Chunk]:
        """Simple fixed-size chunking"""
        splitter = CharacterTextSplitter(
            chunk_size=config.chunk_size,
            chunk_overlap=config.chunk_overlap,
            separator="\n"
        )

        text_chunks = splitter.split_text(document.content)
        return ChunkingService._create_chunk_objects(text_chunks, document)

    @staticmethod
    def _chunk_recursive(document: Document, config: ChunkingConfig) -> List[Chunk]:
        """Recursive chunking that tries to maintain semantic boundaries"""
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=config.chunk_size,
            chunk_overlap=config.chunk_overlap,
            separators=["\n\n", "\n", ". ", " ", ""]
        )

        text_chunks = splitter.split_text(document.content)
        return ChunkingService._create_chunk_objects(text_chunks, document)

    @staticmethod
    def _chunk_semantic(document: Document, config: ChunkingConfig) -> List[Chunk]:
        """Semantic chunking based on paragraph and section breaks"""
        # Split by double newlines (paragraphs) first
        paragraphs = document.content.split('\n\n')

        chunks = []
        current_chunk = []
        current_size = 0

        for para in paragraphs:
            para = para.strip()
            if not para:
                continue

            para_size = len(para)

            # If single paragraph exceeds chunk_size, split it
            if para_size > config.chunk_size:
                if current_chunk:
                    chunks.append('\n\n'.join(current_chunk))
                    current_chunk = []
                    current_size = 0

                # Split large paragraph
                splitter = RecursiveCharacterTextSplitter(
                    chunk_size=config.chunk_size,
                    chunk_overlap=config.chunk_overlap
                )
                sub_chunks = splitter.split_text(para)
                chunks.extend(sub_chunks)
            else:
                # Add to current chunk if it fits
                if current_size + para_size + 2 <= config.chunk_size:  # +2 for \n\n
                    current_chunk.append(para)
                    current_size += para_size + 2
                else:
                    # Start new chunk
                    if current_chunk:
                        chunks.append('\n\n'.join(current_chunk))
                    current_chunk = [para]
                    current_size = para_size

        # Add remaining chunk
        if current_chunk:
            chunks.append('\n\n'.join(current_chunk))

        return ChunkingService._create_chunk_objects(chunks, document)

    @staticmethod
    def _chunk_sentence(document: Document, config: ChunkingConfig) -> List[Chunk]:
        """Sentence-based chunking"""
        # Simple sentence splitting
        sentences = re.split(r'(?<=[.!?])\s+', document.content)

        chunks = []
        current_chunk = []
        current_size = 0

        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue

            sentence_size = len(sentence)

            if current_size + sentence_size + 1 <= config.chunk_size:
                current_chunk.append(sentence)
                current_size += sentence_size + 1
            else:
                if current_chunk:
                    chunks.append(' '.join(current_chunk))
                current_chunk = [sentence]
                current_size = sentence_size

        # Add remaining chunk
        if current_chunk:
            chunks.append(' '.join(current_chunk))

        return ChunkingService._create_chunk_objects(chunks, document)

    @staticmethod
    def _create_chunk_objects(text_chunks: List[str], document: Document) -> List[Chunk]:
        """Convert text chunks to Chunk objects"""
        chunks = []

        for idx, text in enumerate(text_chunks):
            if text.strip():  # Skip empty chunks
                chunk = Chunk(
                    id=str(uuid.uuid4()),
                    document_id=document.id,
                    content=text.strip(),
                    chunk_index=idx,
                    metadata={
                        'document_filename': document.filename,
                        'document_type': document.file_type
                    }
                )
                chunks.append(chunk)

        return chunks
