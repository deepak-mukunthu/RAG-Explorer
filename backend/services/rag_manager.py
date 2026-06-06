from typing import List, Dict, Optional
import time
import json
import os
from models.schemas import (
    RAGConfig, Document, Chunk, QueryRequest, QueryResponse,
    RetrievedChunk, ComparisonRequest, ComparisonResponse, ComparisonResult
)
from services.document_loader import DocumentLoader
from services.chunking_service import ChunkingService
from services.embedding_service import EmbeddingService
from services.index_service import IndexService
from services.retrieval_service import RetrievalService
from services.qa_service import QAService


class RAGManager:
    """Main manager class that orchestrates the RAG pipeline"""

    def __init__(self, storage_path: str = "./data"):
        self.storage_path = storage_path
        os.makedirs(storage_path, exist_ok=True)
        os.makedirs(os.path.join(storage_path, "documents"), exist_ok=True)
        os.makedirs(os.path.join(storage_path, "configs"), exist_ok=True)

        # Initialize services
        self.embedding_service = EmbeddingService()
        self.index_service = IndexService(os.path.join(storage_path, "indexes"))
        self.retrieval_service = RetrievalService(self.embedding_service)
        self.qa_service = QAService()

        # In-memory storage
        self.documents: Dict[str, Document] = {}
        self.configs: Dict[str, RAGConfig] = {}
        self.chunks: Dict[str, List[Chunk]] = {}  # config_id -> chunks
        self.embeddings: Dict[str, List[List[float]]] = {}  # config_id -> embeddings

        # Load persisted data
        self._load_data()

        # Create default configuration if none exist
        self._ensure_default_config()

    def add_document(self, file_path: str, filename: str) -> Document:
        """Add a new document"""
        document = DocumentLoader.load_document(file_path, filename)
        self.documents[document.id] = document

        # Save document metadata
        self._save_document_metadata(document)

        return document

    def get_documents(self) -> List[Document]:
        """Get all documents"""
        return list(self.documents.values())

    def get_document(self, doc_id: str) -> Optional[Document]:
        """Get a specific document"""
        return self.documents.get(doc_id)

    def delete_document(self, doc_id: str):
        """Delete a document"""
        if doc_id in self.documents:
            del self.documents[doc_id]
            # Also remove from any configs using it
            for config_id in list(self.chunks.keys()):
                self.chunks[config_id] = [
                    chunk for chunk in self.chunks[config_id]
                    if chunk.document_id != doc_id
                ]

    def create_config(self, config: RAGConfig) -> RAGConfig:
        """Create a new RAG configuration"""
        import uuid
        from datetime import datetime

        config.id = str(uuid.uuid4())
        config.created_at = datetime.now()
        self.configs[config.id] = config

        # Save config
        self._save_config(config)

        return config

    def get_configs(self) -> List[RAGConfig]:
        """Get all configurations"""
        return list(self.configs.values())

    def get_config(self, config_id: str) -> Optional[RAGConfig]:
        """Get a specific configuration"""
        return self.configs.get(config_id)

    def delete_config(self, config_id: str):
        """Delete a configuration"""
        if config_id in self.configs:
            del self.configs[config_id]
            if config_id in self.chunks:
                del self.chunks[config_id]
            if config_id in self.embeddings:
                del self.embeddings[config_id]

    def get_chunks(self, config_id: str) -> Optional[List[Chunk]]:
        """Get all chunks for a configuration"""
        return self.chunks.get(config_id)

    def build_index(self, config_id: str, document_ids: Optional[List[str]] = None):
        """Build index for a configuration"""
        config = self.configs.get(config_id)
        if not config:
            raise ValueError(f"Config {config_id} not found")

        # Get documents to index
        docs_to_index = []
        if document_ids:
            docs_to_index = [self.documents[doc_id] for doc_id in document_ids if doc_id in self.documents]
        else:
            docs_to_index = list(self.documents.values())

        if not docs_to_index:
            raise ValueError("No documents to index")

        # Chunk documents
        all_chunks = []
        for doc in docs_to_index:
            chunks = ChunkingService.chunk_document(doc, config.chunking)
            all_chunks.extend(chunks)

        self.chunks[config_id] = all_chunks

        # Generate embeddings
        chunk_texts = [chunk.content for chunk in all_chunks]
        embeddings = self.embedding_service.embed_texts(chunk_texts, config.embedding)
        self.embeddings[config_id] = embeddings

        # Create and populate index
        dimension = self.embedding_service.get_embedding_dimension(config.embedding)
        self.index_service.create_index(config_id, config.indexing, dimension)
        self.index_service.add_vectors(config_id, config.indexing, all_chunks, embeddings)
        self.index_service.save_index(config_id, config.indexing)

    def query(self, request: QueryRequest) -> QueryResponse:
        """Query the RAG system"""
        start_time = time.time()

        config = self.configs.get(request.config_id)
        if not config:
            raise ValueError(f"Config {request.config_id} not found")

        if request.config_id not in self.chunks:
            raise ValueError(f"Index not built yet. Please build the index for this configuration first by going to the Configurations tab and clicking 'Build Index'.")

        # Get chunks to search
        chunks_to_search = self.chunks[request.config_id]
        embeddings_to_search = self.embeddings[request.config_id]

        # Filter by document IDs if specified
        if request.document_ids:
            filtered_chunks = []
            filtered_embeddings = []
            for i, chunk in enumerate(chunks_to_search):
                if chunk.document_id in request.document_ids:
                    filtered_chunks.append(chunk)
                    filtered_embeddings.append(embeddings_to_search[i])
            chunks_to_search = filtered_chunks
            embeddings_to_search = filtered_embeddings

        # Retrieve relevant chunks
        retrieved = self.retrieval_service.retrieve(
            request.query,
            chunks_to_search,
            embeddings_to_search,
            config.retrieval,
            config.embedding
        )

        # Generate answer
        retrieved_chunks_only = [chunk for chunk, _ in retrieved]
        answer = self.qa_service.generate_answer(
            request.query,
            retrieved_chunks_only,
            config.llm_model
        )

        # Build response
        retrieved_chunk_objects = []
        for chunk, score in retrieved:
            doc = self.documents.get(chunk.document_id)
            retrieved_chunk_objects.append(
                RetrievedChunk(
                    chunk=chunk,
                    score=score,
                    document_filename=doc.filename if doc else "Unknown"
                )
            )

        response_time = (time.time() - start_time) * 1000  # Convert to ms

        return QueryResponse(
            answer=answer,
            retrieved_chunks=retrieved_chunk_objects,
            config_used=config,
            response_time_ms=response_time,
            metadata={
                'num_chunks_searched': len(chunks_to_search),
                'num_retrieved': len(retrieved)
            }
        )

    def compare_configs(self, request: ComparisonRequest) -> ComparisonResponse:
        """Compare multiple configurations on the same query"""
        start_time = time.time()

        results = []
        for config_id in request.config_ids:
            query_request = QueryRequest(
                query=request.query,
                config_id=config_id,
                document_ids=request.document_ids
            )

            try:
                response = self.query(query_request)
                config = self.configs[config_id]
                results.append(
                    ComparisonResult(
                        config_id=config_id,
                        config_name=config.name,
                        response=response
                    )
                )
            except Exception as e:
                # Log error but continue with other configs
                print(f"Error querying config {config_id}: {e}")

        total_time = (time.time() - start_time) * 1000

        return ComparisonResponse(
            results=results,
            total_time_ms=total_time
        )

    def _save_document_metadata(self, document: Document):
        """Save document metadata to disk"""
        metadata_path = os.path.join(self.storage_path, "documents", f"{document.id}.json")
        with open(metadata_path, 'w') as f:
            json.dump(document.model_dump(), f, default=str)

    def _save_config(self, config: RAGConfig):
        """Save config to disk"""
        config_path = os.path.join(self.storage_path, "configs", f"{config.id}.json")
        with open(config_path, 'w') as f:
            json.dump(config.model_dump(), f, default=str)

    def _load_data(self):
        """Load persisted data from disk"""
        # Load documents
        docs_dir = os.path.join(self.storage_path, "documents")
        if os.path.exists(docs_dir):
            for filename in os.listdir(docs_dir):
                if filename.endswith('.json'):
                    with open(os.path.join(docs_dir, filename), 'r') as f:
                        doc_data = json.load(f)
                        doc = Document(**doc_data)
                        self.documents[doc.id] = doc

        # Load configs
        configs_dir = os.path.join(self.storage_path, "configs")
        if os.path.exists(configs_dir):
            for filename in os.listdir(configs_dir):
                if filename.endswith('.json'):
                    with open(os.path.join(configs_dir, filename), 'r') as f:
                        config_data = json.load(f)
                        config = RAGConfig(**config_data)
                        self.configs[config.id] = config

    def _ensure_default_config(self):
        """Create a default configuration if none exist"""
        if not self.configs:
            from models.schemas import (
                ChunkingConfig, ChunkingStrategy,
                EmbeddingConfig, EmbeddingModel,
                RetrievalConfig, RetrievalMethod,
                IndexConfig, IndexType, LLMModel
            )

            default_config = RAGConfig(
                name="Default Configuration (Local)",
                description="Local RAG setup with sentence transformers - no API key required",
                chunking=ChunkingConfig(
                    strategy=ChunkingStrategy.RECURSIVE,
                    chunk_size=800,
                    chunk_overlap=150
                ),
                embedding=EmbeddingConfig(
                    model=EmbeddingModel.SENTENCE_TRANSFORMER
                ),
                retrieval=RetrievalConfig(
                    method=RetrievalMethod.VECTOR_SIMILARITY,
                    top_k=3,
                    similarity_threshold=None  # No threshold - return top_k results
                ),
                indexing=IndexConfig(
                    index_type=IndexType.IN_MEMORY
                ),
                llm_model=LLMModel.GPT_35
            )

            self.create_config(default_config)
