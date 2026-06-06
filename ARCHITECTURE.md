# RAG Exploration Platform - Architecture

## System Architecture Diagram

```mermaid
graph TB
    subgraph "Frontend - React Application"
        UI[User Interface]
        UI --> DocTab[Documents Tab]
        UI --> ConfigTab[Configurations Tab]
        UI --> QueryTab[Query & Test Tab]
        UI --> CompareTab[Compare Tab]
        UI --> ChunksTab[Chunks Tab]
        
        DocTab --> DocComp[Document Components]
        ConfigTab --> ConfigComp[Configuration Components]
        QueryTab --> QueryComp[Query Components]
        CompareTab --> CompareComp[Comparison Components]
        ChunksTab --> ChunksComp[Chunks Viewer]
        
        API[API Client<br/>Axios]
        DocComp --> API
        ConfigComp --> API
        QueryComp --> API
        CompareComp --> API
        ChunksComp --> API
    end

    subgraph "Backend - FastAPI Application"
        REST[REST API Endpoints<br/>FastAPI]
        API -->|HTTP/JSON| REST
        
        REST --> RAGMgr[RAG Manager<br/>Orchestration Layer]
        
        RAGMgr --> DocLoader[Document Loader]
        RAGMgr --> ChunkSvc[Chunking Service]
        RAGMgr --> EmbedSvc[Embedding Service]
        RAGMgr --> IndexSvc[Index Service]
        RAGMgr --> RetrievalSvc[Retrieval Service]
        RAGMgr --> QASvc[QA Service]
    end

    subgraph "Document Processing Pipeline"
        DocLoader -->|Load| DocTypes[PDF, TXT, MD, DOCX]
        ChunkSvc -->|Strategies| ChunkStrategies[Fixed Size<br/>Recursive<br/>Semantic<br/>Sentence]
    end

    subgraph "Embedding Layer"
        EmbedSvc --> OpenAIEmbed[OpenAI Embeddings<br/>ada-002<br/>text-embedding-3-small<br/>text-embedding-3-large]
        EmbedSvc --> LocalEmbed[Sentence Transformers<br/>all-MiniLM-L6-v2<br/>all-mpnet-base-v2]
    end

    subgraph "Vector Index Layer"
        IndexSvc --> FAISSIdx[FAISS Index<br/>Fast Similarity Search]
        IndexSvc --> ChromaIdx[ChromaDB<br/>Persistent Vector DB]
        IndexSvc --> MemIdx[In-Memory Index<br/>Simple Storage]
    end

    subgraph "Retrieval Methods"
        RetrievalSvc --> VecSim[Vector Similarity<br/>Cosine Distance]
        RetrievalSvc --> BM25[BM25<br/>Keyword Search]
        RetrievalSvc --> Hybrid[Hybrid<br/>Vector + BM25]
        RetrievalSvc --> Rerank[Rerank<br/>Two-Stage Retrieval]
    end

    subgraph "Answer Generation"
        QASvc --> GPT[OpenAI GPT<br/>GPT-3.5 Turbo<br/>GPT-4 Turbo]
        QASvc --> Claude[Anthropic Claude<br/>Claude 3 Opus<br/>Claude 3.5 Sonnet]
        QASvc --> Fallback[Fallback Mode<br/>No API Key]
    end

    subgraph "Storage Layer"
        Storage[(File System Storage)]
        RAGMgr -.->|Persist| Storage
        Storage --> DocStore[Documents JSON]
        Storage --> ConfigStore[Configurations JSON]
        Storage --> IndexStore[Index Files<br/>FAISS/Pickle]
    end

    subgraph "External APIs"
        OpenAIAPI[OpenAI API]
        AnthropicAPI[Anthropic API]
        
        OpenAIEmbed -->|API Call| OpenAIAPI
        GPT -->|API Call| OpenAIAPI
        Claude -->|API Call| AnthropicAPI
    end

    subgraph "Configuration Management"
        RAGMgr --> ConfigData[Configuration Data<br/>- Chunking Strategy<br/>- Embedding Model<br/>- Retrieval Method<br/>- Index Type<br/>- LLM Model]
    end

    style UI fill:#e1f5ff
    style REST fill:#fff4e6
    style RAGMgr fill:#f3e5f5
    style Storage fill:#e8f5e9
    style OpenAIAPI fill:#ffebee
    style AnthropicAPI fill:#ffebee
```

## Component Details

### Frontend Layer (React)

**Purpose**: User interface for document management, configuration, and RAG testing

**Key Components**:
- **Documents Tab**: Upload, view, delete documents (PDF, TXT, MD, DOCX)
- **Configurations Tab**: Create, manage, build indexes for RAG configurations
- **Query & Test Tab**: Ask questions and see retrieved chunks with answers
- **Compare Tab**: Side-by-side comparison of multiple RAG configurations
- **Chunks Tab**: View all document chunks for a configuration

**Technologies**:
- React 18
- Axios for API communication
- Recharts for visualization
- React Router for navigation

### Backend Layer (FastAPI)

**Purpose**: RESTful API server orchestrating the RAG pipeline

**Key Services**:

#### 1. RAG Manager (Orchestration)
- Central coordinator for all RAG operations
- Manages in-memory state (documents, configs, chunks, embeddings)
- Handles persistence to filesystem
- Coordinates between all services

#### 2. Document Loader
- Loads documents from multiple formats
- Extracts text from PDF, TXT, MD, DOCX
- Preserves document metadata

#### 3. Chunking Service
Splits documents into chunks using various strategies:
- **Fixed Size**: Simple character-based chunks
- **Recursive**: Smart splitting at paragraph/sentence boundaries
- **Semantic**: Split by semantic units (paragraphs)
- **Sentence**: Split by individual sentences

Parameters: chunk_size (100-4000), chunk_overlap (0-1000)

#### 4. Embedding Service
Converts text chunks into vector embeddings:
- **OpenAI Models** (requires API key):
  - text-embedding-ada-002 (1536 dims)
  - text-embedding-3-small (1536 dims)
  - text-embedding-3-large (3072 dims)
- **Local Models** (no API key):
  - sentence-transformers/all-MiniLM-L6-v2 (384 dims)
  - sentence-transformers/all-mpnet-base-v2 (768 dims)

#### 5. Index Service
Creates and manages vector indexes:
- **FAISS**: Fast approximate nearest neighbor search (Facebook AI)
- **ChromaDB**: Persistent vector database
- **In-Memory**: Simple Python list storage

#### 6. Retrieval Service
Retrieves relevant chunks using various methods:
- **Vector Similarity**: Cosine similarity between query and chunk embeddings
- **BM25**: Traditional keyword-based search (Okapi BM25)
- **Hybrid**: Weighted combination of vector + BM25 (α parameter)
- **Rerank**: Two-stage retrieval with reranking

Parameters: top_k (1-20), similarity_threshold (0.0-1.0), alpha (0.0-1.0)

#### 7. QA Service
Generates answers using LLMs:
- **OpenAI GPT**: GPT-3.5 Turbo, GPT-4 Turbo
- **Anthropic Claude**: Claude 3 Opus, Claude 3.5 Sonnet
- **Fallback Mode**: Returns raw chunks when no API key is configured

### Data Flow

#### Document Upload Flow
```
User → Upload Document → Document Loader → Extract Text → Store Document JSON
```

#### Index Building Flow
```
Select Config → Get Documents → Chunk Documents → Generate Embeddings → 
Create Vector Index → Store Index → Ready for Query
```

#### Query Flow
```
User Query → Select Config → Embed Query → Retrieve Similar Chunks → 
Generate Answer with LLM → Return Answer + Sources
```

#### Comparison Flow
```
User Query → Select Multiple Configs → Execute Query for Each Config → 
Aggregate Results → Compare Metrics → Return Side-by-Side Results
```

## Storage Architecture

```
data/
├── documents/          # Document metadata (JSON)
│   └── {doc_id}.json
├── configs/           # Configuration definitions (JSON)
│   └── {config_id}.json
├── indexes/           # Vector indexes
│   ├── {config_id}.faiss
│   └── {config_id}.pkl
└── uploads/           # Temporary upload directory
```

## API Endpoints

### Documents
- `POST /documents/upload` - Upload a document
- `GET /documents` - List all documents
- `GET /documents/{id}` - Get document details
- `DELETE /documents/{id}` - Delete document

### Configurations
- `POST /configs` - Create configuration
- `GET /configs` - List all configurations
- `GET /configs/{id}` - Get configuration details
- `DELETE /configs/{id}` - Delete configuration
- `POST /configs/{id}/build-index` - Build index for configuration
- `GET /configs/{id}/chunks` - Get chunks for configuration

### Query & Compare
- `POST /query` - Query RAG system
- `POST /compare` - Compare multiple configurations

### Health
- `GET /` - API info
- `GET /health` - Health check

## Configuration Options

### RAG Configuration Schema
```json
{
  "name": "Configuration Name",
  "description": "Description",
  "chunking": {
    "strategy": "recursive",
    "chunk_size": 800,
    "chunk_overlap": 150
  },
  "embedding": {
    "model": "sentence-transformers/all-MiniLM-L6-v2"
  },
  "retrieval": {
    "method": "vector_similarity",
    "top_k": 3,
    "similarity_threshold": null,
    "alpha": 0.5
  },
  "indexing": {
    "index_type": "in_memory"
  },
  "llm_model": "gpt-3.5-turbo"
}
```

## Performance Characteristics

### Embedding Models
| Model | Dimensions | Speed | Quality | API Required |
|-------|-----------|-------|---------|--------------|
| all-MiniLM-L6-v2 | 384 | Fast | Good | No |
| all-mpnet-base-v2 | 768 | Medium | Better | No |
| text-embedding-3-small | 1536 | Fast | Excellent | Yes |
| text-embedding-3-large | 3072 | Medium | Best | Yes |

### Index Types
| Type | Speed | Memory | Persistence | Scale |
|------|-------|--------|-------------|-------|
| In-Memory | Fastest | High | No | Small |
| FAISS | Very Fast | Medium | Yes | Large |
| ChromaDB | Fast | Medium | Yes | Large |

### Retrieval Methods
| Method | Speed | Quality | Use Case |
|--------|-------|---------|----------|
| Vector Similarity | Fast | Good | General purpose |
| BM25 | Very Fast | Good | Keyword-heavy queries |
| Hybrid | Medium | Better | Balanced approach |
| Rerank | Slower | Best | High accuracy needed |

## Deployment Considerations

### Environment Variables
```bash
OPENAI_API_KEY=sk-...          # For OpenAI embeddings/LLMs
ANTHROPIC_API_KEY=sk-ant-...   # For Claude LLMs
```

### Resource Requirements
- **CPU**: 2+ cores recommended
- **RAM**: 4GB minimum, 8GB+ for large documents
- **Disk**: Varies by document count and index type
- **Network**: Required for API-based models

### Scaling Considerations
- Frontend: Static hosting (CDN)
- Backend: Horizontal scaling with load balancer
- Storage: Shared filesystem or object storage (S3)
- Embeddings: Cache frequently used embeddings
- Indexes: FAISS/ChromaDB for production scale

## Security Considerations

- API keys stored in environment variables (not committed)
- CORS configured for frontend-backend communication
- File upload validation (type, size)
- Sandbox restrictions for file operations
- No authentication (demo/development setup)

## Future Enhancements

1. **Authentication & Authorization**: User management, API keys
2. **Document Processing**: OCR for images, table extraction
3. **Advanced Chunking**: Sliding window, hierarchical chunking
4. **Multi-modal**: Image embeddings, audio transcription
5. **Caching**: Redis for embeddings and results
6. **Monitoring**: Metrics, logging, tracing
7. **Batch Processing**: Async document processing
8. **Fine-tuning**: Custom embedding models
9. **Hybrid Search**: Elasticsearch integration
10. **Evaluation**: Automated testing with ground truth

## Technology Stack Summary

**Frontend**:
- React 18
- Axios
- Recharts
- React Router

**Backend**:
- Python 3.9+
- FastAPI
- Pydantic
- uvicorn

**ML/AI**:
- OpenAI API (embeddings, GPT)
- Anthropic API (Claude)
- sentence-transformers
- FAISS
- ChromaDB
- scikit-learn
- rank-bm25

**Document Processing**:
- PyPDF2 (PDF)
- python-docx (DOCX)
- Built-in (TXT, MD)

**Storage**:
- Local filesystem (JSON, pickle)
- Vector indexes (FAISS/ChromaDB)
