# RAG Exploration Platform - Feature Guide

## Overview

This platform provides a complete environment for experimenting with Retrieval-Augmented Generation (RAG) techniques. Users can upload documents, configure different RAG strategies, test them with Q&A, and compare results side-by-side.

## Feature Matrix

### Document Management ✓

| Feature | Status | Description |
|---------|--------|-------------|
| PDF Upload | ✓ | Extract text from PDF documents |
| TXT Upload | ✓ | Plain text file support |
| Markdown Upload | ✓ | Markdown document support |
| DOCX Upload | ✓ | Microsoft Word document support |
| Document List | ✓ | View all uploaded documents |
| Document Metadata | ✓ | Size, type, upload date tracking |
| Document Delete | ✓ | Remove documents from storage |
| Batch Upload | ⚠️ | Future: Upload multiple files at once |
| Document Preview | ⚠️ | Future: Preview document content |

### Chunking Strategies ✓

| Strategy | Implemented | Best For |
|----------|-------------|----------|
| Fixed Size | ✓ | Simple use cases, testing |
| Recursive | ✓ | General purpose, mixed documents |
| Semantic | ✓ | High-quality retrieval |
| Sentence | ✓ | Q&A, dialogue systems |
| Paragraph | ⚠️ | Future: Paragraph-aware splitting |
| Token-based | ⚠️ | Future: Exact token count control |

**Configurable Parameters**:
- Chunk size (100-4000 characters)
- Chunk overlap (0-1000 characters)

### Embedding Models ✓

| Model | Type | Dimensions | API/Local |
|-------|------|------------|-----------|
| text-embedding-ada-002 | OpenAI | 1536 | API |
| text-embedding-3-small | OpenAI | 1536 | API |
| text-embedding-3-large | OpenAI | 3072 | API |
| all-MiniLM-L6-v2 | Sentence Transformer | 384 | Local |
| all-mpnet-base-v2 | Sentence Transformer | 768 | Local |

**Future Models**:
- Cohere embed models
- BGE-large
- Custom fine-tuned models

### Retrieval Methods ✓

| Method | Description | Speed | Quality |
|--------|-------------|-------|---------|
| Vector Similarity | Cosine similarity search | Fast | High |
| BM25 | Keyword-based ranking | Very Fast | Medium |
| Hybrid | Vector + BM25 combined | Medium | Very High |
| Rerank | Two-stage retrieval | Slow | Highest |

**Configurable Parameters**:
- Top-K results (1-20)
- Similarity threshold (0.0-1.0)
- Hybrid alpha weight (0.0-1.0)

### Index Types ✓

| Type | Description | Persistence | Best For |
|------|-------------|-------------|----------|
| FAISS | Facebook AI Similarity Search | File-based | Production, speed |
| ChromaDB | Vector database | Persistent | Production, features |
| In-Memory | Simple array storage | Session only | Development, testing |

### LLM Support ✓

| Model | Provider | Cost | Quality |
|-------|----------|------|---------|
| GPT-3.5 Turbo | OpenAI | Low | Good |
| GPT-4 Turbo | OpenAI | High | Excellent |
| Claude 3 Opus | Anthropic | High | Excellent |
| Claude 3.5 Sonnet | Anthropic | Medium | Very Good |

### Query & Testing ✓

**Features**:
- ✓ Interactive Q&A interface
- ✓ Real-time answer generation
- ✓ Source chunk display with scores
- ✓ Response time metrics
- ✓ Query history
- ✓ Document filtering
- ✓ Configuration selection

**Metrics Displayed**:
- Response time (ms)
- Number of chunks searched
- Number of chunks retrieved
- Relevance scores
- Source documents

### Comparison Mode ✓

**Features**:
- ✓ Multi-configuration selection
- ✓ Side-by-side answer comparison
- ✓ Performance charts
- ✓ Response time comparison
- ✓ Relevance score comparison
- ✓ Source chunk comparison
- ✓ Summary statistics

**Visualizations**:
- Response time bar chart
- Average score comparison
- Configuration details

### Configuration Management ✓

**Features**:
- ✓ Create custom configurations
- ✓ Save/load configurations
- ✓ Configuration list view
- ✓ Configuration details
- ✓ Delete configurations
- ✓ Build index per configuration
- ✓ Index status tracking

**Configuration Includes**:
- Name and description
- Chunking strategy and parameters
- Embedding model
- Retrieval method and parameters
- Index type
- LLM model

## User Workflows

### Workflow 1: Basic RAG Setup

1. **Upload Documents**
   - Navigate to Documents page
   - Upload your knowledge sources
   - Verify documents appear in list

2. **Create Configuration**
   - Go to Configurations page
   - Click "Create Configuration"
   - Choose strategy components
   - Name and save configuration

3. **Build Index**
   - Click "Build Index" on configuration
   - Wait for processing (few seconds to minutes)
   - Verify success message

4. **Test with Queries**
   - Go to Query & Test page
   - Select your configuration
   - Ask questions
   - Review answers and sources

### Workflow 2: Strategy Comparison

1. **Create Multiple Configs**
   - Create 2-4 different configurations
   - Vary one parameter at a time
   - Example: Same config with different chunking strategies

2. **Build All Indexes**
   - Build index for each configuration
   - Ensure all are ready for testing

3. **Compare Performance**
   - Go to Compare page
   - Select configurations
   - Enter test query
   - Analyze results side-by-side

4. **Iterate and Improve**
   - Note which config performs best
   - Adjust parameters
   - Re-test and compare

### Workflow 3: Experimentation

1. **Define Test Questions**
   - Prepare diverse test queries
   - Include simple and complex questions
   - Cover different aspects of your documents

2. **Create Test Matrix**
   - Create configs for each parameter combination
   - Document your hypothesis
   - Build all indexes

3. **Run Tests**
   - Test each config with all questions
   - Record performance metrics
   - Note qualitative differences

4. **Analyze Results**
   - Compare response times
   - Evaluate answer quality
   - Identify best strategy for your use case

## Performance Characteristics

### Typical Response Times

| Operation | Time Range | Notes |
|-----------|------------|-------|
| Document upload | 100ms - 2s | Depends on file size |
| Chunking | 50ms - 500ms | Varies by strategy and doc size |
| Embedding generation | 200ms - 5s | API: fast, Local: slower |
| Index building | 1s - 60s | Depends on doc count and size |
| Query retrieval | 10ms - 200ms | FAISS fastest, rerank slowest |
| Answer generation | 500ms - 5s | Depends on LLM and context size |
| Full query (end-to-end) | 1s - 10s | Includes retrieval + generation |

### Scalability Limits

| Resource | Limit | Notes |
|----------|-------|-------|
| Max document size | ~50 MB | Memory constraints |
| Max documents | ~1000s | Depends on index type |
| Max chunks | ~100k | In-memory: lower, FAISS: higher |
| Concurrent queries | ~10 | Rate limited by LLM APIs |
| Index size | ~1 GB | Disk space dependent |

## API Endpoints

### Documents
```
POST   /documents/upload     Upload a document
GET    /documents            List all documents  
GET    /documents/{id}       Get document details
DELETE /documents/{id}       Delete document
```

### Configurations
```
POST   /configs              Create configuration
GET    /configs              List configurations
GET    /configs/{id}         Get configuration
DELETE /configs/{id}         Delete configuration
POST   /configs/{id}/build-index   Build index
```

### Query
```
POST   /query                Execute query
POST   /compare              Compare configurations
```

### System
```
GET    /                     API info
GET    /health               Health check
```

## Technology Stack

### Backend Technologies
- **FastAPI**: Modern async web framework
- **Pydantic**: Data validation and settings
- **LangChain**: RAG orchestration
- **FAISS**: Vector similarity search
- **ChromaDB**: Vector database
- **Sentence Transformers**: Local embeddings
- **OpenAI SDK**: GPT models
- **Anthropic SDK**: Claude models
- **pypdf**: PDF text extraction
- **python-docx**: DOCX processing
- **rank-bm25**: BM25 implementation

### Frontend Technologies
- **React 18**: UI framework
- **React Router**: Client-side routing
- **TailwindCSS**: Utility-first styling
- **Recharts**: Data visualization
- **Axios**: HTTP client

## Extension Possibilities

### Near-term Additions
- [ ] Batch document upload
- [ ] Document preview
- [ ] Export results to CSV/JSON
- [ ] Save query history
- [ ] User authentication
- [ ] Multi-user support

### Advanced Features
- [ ] Multi-hop retrieval
- [ ] Query rewriting (HyDE, multi-query)
- [ ] Contextual compression
- [ ] Conversation memory
- [ ] Fine-tuning embeddings
- [ ] Custom reranking models

### Enterprise Features
- [ ] Role-based access control
- [ ] Audit logging
- [ ] SSO integration
- [ ] Bulk document import
- [ ] Scheduled index updates
- [ ] Cost tracking and budgets

## Known Limitations

1. **No Real-time Updates**: Indexes must be rebuilt after adding documents
2. **Single-user**: No authentication or multi-tenancy
3. **Memory Constraints**: Large documents may cause issues
4. **No Caching**: Embeddings recomputed for each index build
5. **Basic UI**: Minimal styling, desktop-focused
6. **No Async Query**: Only one query at a time per session
7. **Limited File Types**: Only PDF, TXT, MD, DOCX supported
8. **API Keys Required**: OpenAI/Anthropic keys needed for full functionality

## Security Considerations

- **API Keys**: Stored in `.env`, never committed to git
- **File Upload**: Limited to specific file types
- **No Authentication**: Anyone with access can use the system
- **Local Storage**: All data stored locally, not encrypted
- **CORS**: Configured for localhost only

## Support & Resources

- **Documentation**: See README.md, QUICKSTART.md, DEVELOPMENT.md
- **Sample Data**: Included in `sample_documents/`
- **API Docs**: http://localhost:8000/docs (when running)
- **Issues**: Use for bug reports and feature requests
