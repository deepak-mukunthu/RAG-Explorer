# Project Structure

```
RAG-Exploration/
├── README.md                   # Main project documentation
├── QUICKSTART.md              # Quick start guide
├── setup.sh                   # Automated setup script
├── .gitignore                 # Git ignore file
│
├── backend/                   # FastAPI backend
│   ├── __init__.py
│   ├── main.py               # FastAPI application entry point
│   ├── requirements.txt      # Python dependencies
│   ├── .env.example          # Environment variables template
│   ├── .env                  # Your API keys (not in git)
│   │
│   ├── models/               # Pydantic models & schemas
│   │   ├── __init__.py
│   │   └── schemas.py        # Data models for RAG components
│   │
│   ├── services/             # Core RAG services
│   │   ├── __init__.py
│   │   ├── document_loader.py    # Load PDF, TXT, MD, DOCX
│   │   ├── chunking_service.py   # Text chunking strategies
│   │   ├── embedding_service.py  # Generate embeddings
│   │   ├── index_service.py      # Vector index management
│   │   ├── retrieval_service.py  # Retrieval algorithms
│   │   ├── qa_service.py         # LLM Q&A generation
│   │   └── rag_manager.py        # Main orchestrator
│   │
│   ├── api/                  # API endpoints (future expansion)
│   │   └── __init__.py
│   │
│   └── data/                 # Data storage (auto-created)
│       ├── documents/        # Document metadata
│       ├── uploads/          # Temporary upload storage
│       ├── configs/          # Configuration files
│       └── indexes/          # Vector indexes
│
└── frontend/                 # React frontend
    ├── package.json          # Node dependencies
    ├── tailwind.config.js    # Tailwind CSS config
    ├── postcss.config.js     # PostCSS config
    │
    ├── public/
    │   └── index.html        # HTML template
    │
    └── src/
        ├── index.js          # React entry point
        ├── index.css         # Global styles
        ├── App.js            # Main app component
        │
        ├── pages/            # Page components
        │   ├── DocumentsPage.js        # Upload & manage documents
        │   ├── ConfigurationsPage.js   # Create & manage configs
        │   ├── QueryPage.js            # Interactive Q&A
        │   └── ComparePage.js          # Compare configurations
        │
        └── services/
            └── api.js        # API client functions
```

## Component Architecture

### Backend Services

#### DocumentLoader
- Handles file upload and text extraction
- Supports: PDF, TXT, MD, DOCX
- Returns structured Document objects

#### ChunkingService
- Implements 4 chunking strategies:
  - Fixed Size: Simple character-based chunking
  - Recursive: Smart splitting with separators
  - Semantic: Paragraph-aware chunking
  - Sentence: Sentence-based chunking
- Configurable chunk size and overlap

#### EmbeddingService
- Supports multiple embedding models:
  - OpenAI: ada-002, text-embedding-3-small/large
  - Sentence Transformers: local models
- Returns dense vector representations

#### IndexService
- Manages vector indexes:
  - FAISS: Fast similarity search
  - ChromaDB: Persistent vector database
  - In-Memory: Simple array-based storage
- Handles index creation, insertion, and search

#### RetrievalService
- Implements 4 retrieval methods:
  - Vector Similarity: Cosine similarity
  - BM25: Keyword-based search
  - Hybrid: Weighted combination
  - Rerank: Two-stage retrieval
- Returns ranked chunks with scores

#### QAService
- Generates answers using LLMs:
  - OpenAI: GPT-3.5, GPT-4
  - Anthropic: Claude 3 Opus/Sonnet
- Builds context from retrieved chunks
- Returns natural language answers

#### RAGManager
- Orchestrates the entire pipeline
- Manages documents, configs, indexes
- Handles query execution and comparison
- Persists data to disk

### Frontend Pages

#### DocumentsPage
- Upload interface
- Document list with metadata
- Delete functionality

#### ConfigurationsPage
- Configuration creation modal
- Configuration cards with details
- Index building triggers

#### QueryPage
- Configuration selector
- Query input
- Real-time results with sources
- Performance metrics

#### ComparePage
- Multi-select configuration picker
- Side-by-side result comparison
- Performance charts
- Summary statistics

## Data Flow

### Document Upload Flow
```
User uploads file → DocumentLoader extracts text → 
Document saved to storage → Metadata persisted → 
UI updated with new document
```

### Index Building Flow
```
User triggers build → RAGManager gets config → 
ChunkingService splits documents → 
EmbeddingService generates vectors → 
IndexService creates index → 
Index persisted to disk
```

### Query Flow
```
User enters query → EmbeddingService embeds query → 
RetrievalService searches index → 
Top-K chunks retrieved → 
QAService generates answer → 
Results returned with sources
```

### Comparison Flow
```
User selects configs → Query executed per config → 
Results aggregated → 
Performance metrics calculated → 
Side-by-side display rendered
```

## API Endpoints

### Documents
- `POST /documents/upload` - Upload a document
- `GET /documents` - List all documents
- `GET /documents/{id}` - Get document details
- `DELETE /documents/{id}` - Delete a document

### Configurations
- `POST /configs` - Create a configuration
- `GET /configs` - List all configurations
- `GET /configs/{id}` - Get configuration details
- `DELETE /configs/{id}` - Delete a configuration
- `POST /configs/{id}/build-index` - Build index for config

### Query
- `POST /query` - Execute a query
- `POST /compare` - Compare multiple configurations

## Technology Stack

### Backend
- **FastAPI**: Modern async web framework
- **LangChain**: RAG orchestration framework
- **FAISS**: Vector similarity search
- **ChromaDB**: Vector database
- **Sentence Transformers**: Local embeddings
- **OpenAI/Anthropic**: Cloud LLM APIs

### Frontend
- **React 18**: UI framework
- **React Router**: Client-side routing
- **TailwindCSS**: Utility-first styling
- **Recharts**: Data visualization
- **Axios**: HTTP client

## Extension Points

### Add New Chunking Strategy
1. Add strategy to `ChunkingStrategy` enum in `schemas.py`
2. Implement method in `ChunkingService`
3. Update frontend dropdown

### Add New Embedding Model
1. Add model to `EmbeddingModel` enum in `schemas.py`
2. Implement in `EmbeddingService`
3. Update dimension mapping
4. Update frontend selector

### Add New Retrieval Method
1. Add method to `RetrievalMethod` enum
2. Implement in `RetrievalService`
3. Update frontend options

### Add New Index Type
1. Add type to `IndexType` enum
2. Implement CRUD in `IndexService`
3. Update frontend selector
