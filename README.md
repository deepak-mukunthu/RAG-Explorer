# 🔍 RAG Exploration Platform

An interactive platform for experimenting with and comparing different Retrieval-Augmented Generation (RAG) strategies. Test various chunking methods, embedding models, retrieval algorithms, and LLMs to find the optimal configuration for your use case.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![React](https://img.shields.io/badge/react-18-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-latest-green)

## 🎥 Demo

> **Note**: Add your demo video or GIF here
> 
> You can record a demo using:
> - **Screen recording**: QuickTime (Mac), OBS Studio (cross-platform)
> - **GIF creation**: Convert to GIF using [ezgif.com](https://ezgif.com/)
> - Upload to GitHub or embed from YouTube

### Quick Demo Steps
1. Upload documents (PDF, TXT, MD, DOCX)
2. Create RAG configurations with different strategies
3. Build indexes for your configurations
4. Query your documents and get AI-powered answers
5. Compare multiple configurations side-by-side

## ✨ Features

### 📄 Document Management
- **Multi-format support**: PDF, TXT, Markdown, DOCX
- **Easy upload interface**: Drag-and-drop or file selection
- **Document viewer**: Preview uploaded documents and metadata

### ⚙️ Flexible Configuration
Experiment with different RAG strategies by mixing and matching:

#### Chunking Strategies
- **Fixed Size**: Simple character-based chunks
- **Recursive**: Smart splitting at paragraph/sentence boundaries
- **Semantic**: Split by semantic units (paragraphs)
- **Sentence**: Split by individual sentences

#### Embedding Models
- **OpenAI** (requires API key):
  - text-embedding-ada-002 (1536 dims)
  - text-embedding-3-small (1536 dims)
  - text-embedding-3-large (3072 dims)
- **Local Models** (no API key required):
  - sentence-transformers/all-MiniLM-L6-v2 (384 dims)
  - sentence-transformers/all-mpnet-base-v2 (768 dims)

#### Retrieval Methods
- **Vector Similarity**: Cosine similarity search
- **BM25**: Traditional keyword-based search
- **Hybrid**: Weighted combination of vector + BM25
- **Rerank**: Two-stage retrieval with reranking

#### Vector Indexes
- **FAISS**: Fast approximate nearest neighbor search
- **ChromaDB**: Persistent vector database
- **In-Memory**: Simple storage for small datasets

#### LLM Models
- **OpenAI**: GPT-3.5 Turbo, GPT-4 Turbo
- **Anthropic**: Claude 3 Opus, Claude 3.5 Sonnet
- **Local Mode**: Works without API keys (returns relevant chunks)

### 🔬 Testing & Comparison
- **Interactive Q&A**: Ask questions and get AI-generated answers
- **Source citations**: See which document chunks were used
- **Performance metrics**: Response time, number of chunks searched/retrieved
- **Side-by-side comparison**: Test multiple configurations simultaneously
- **Visual analytics**: Charts comparing different strategies

### 🧩 Chunk Viewer
- Inspect how documents are chunked
- View chunk content, index, and metadata
- Understand how chunking affects retrieval

## 🏗️ Architecture

```mermaid
graph TB
    subgraph "Frontend - React Application"
        UI[User Interface]
        UI --> DocTab[Documents Tab]
        UI --> ConfigTab[Configurations Tab]
        UI --> QueryTab[Query & Test Tab]
        UI --> CompareTab[Compare Tab]
        UI --> ChunksTab[Chunks Tab]
        
        API[API Client - Axios]
        DocTab --> API
        ConfigTab --> API
        QueryTab --> API
        CompareTab --> API
        ChunksTab --> API
    end

    subgraph "Backend - FastAPI Application"
        REST[REST API Endpoints]
        API -->|HTTP/JSON| REST
        
        REST --> RAGMgr[RAG Manager]
        
        RAGMgr --> DocLoader[Document Loader]
        RAGMgr --> ChunkSvc[Chunking Service]
        RAGMgr --> EmbedSvc[Embedding Service]
        RAGMgr --> IndexSvc[Index Service]
        RAGMgr --> RetrievalSvc[Retrieval Service]
        RAGMgr --> QASvc[QA Service]
    end

    subgraph "Embedding Layer"
        EmbedSvc --> OpenAIEmbed[OpenAI Embeddings]
        EmbedSvc --> LocalEmbed[Sentence Transformers]
    end

    subgraph "Vector Index Layer"
        IndexSvc --> FAISSIdx[FAISS Index]
        IndexSvc --> ChromaIdx[ChromaDB]
        IndexSvc --> MemIdx[In-Memory Index]
    end

    subgraph "Retrieval Methods"
        RetrievalSvc --> VecSim[Vector Similarity]
        RetrievalSvc --> BM25[BM25]
        RetrievalSvc --> Hybrid[Hybrid]
        RetrievalSvc --> Rerank[Rerank]
    end

    subgraph "Answer Generation"
        QASvc --> GPT[OpenAI GPT]
        QASvc --> Claude[Anthropic Claude]
        QASvc --> Fallback[Fallback Mode]
    end

    subgraph "Storage Layer"
        Storage[(File System)]
        RAGMgr -.->|Persist| Storage
    end

    style UI fill:#e1f5ff
    style REST fill:#fff4e6
    style RAGMgr fill:#f3e5f5
    style Storage fill:#e8f5e9
```

For detailed architecture documentation, see [ARCHITECTURE.md](ARCHITECTURE.md).

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Node.js 16 or higher
- (Optional) OpenAI API key for advanced embeddings and LLMs
- (Optional) Anthropic API key for Claude models

### Installation

#### 1. Clone the repository
```bash
git clone https://github.com/yourusername/RAG-Exploration.git
cd RAG-Exploration
```

#### 2. Backend Setup
```bash
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure API keys (optional)
cp .env.example .env
# Edit .env and add your API keys
```

#### 3. Frontend Setup
```bash
cd frontend

# Install dependencies
npm install
```

### Running the Application

#### Start Backend
```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

Backend will run on: http://127.0.0.1:8000

#### Start Frontend
```bash
cd frontend
npm start
```

Frontend will run on: http://127.0.0.1:3000

## 📖 Usage Guide

### 1. Upload Documents
- Navigate to the **Documents** tab
- Click "Choose File" or drag-and-drop
- Upload PDF, TXT, MD, or DOCX files
- View uploaded documents in the list

### 2. Create Configuration
- Go to the **Configurations** tab
- Click "Create Configuration"
- Configure your RAG strategy:
  - Choose chunking strategy and parameters
  - Select embedding model (local or API-based)
  - Pick retrieval method
  - Choose index type
  - Select LLM model
- Click "Create" to save

### 3. Build Index
- In the **Configurations** tab
- Click "Build Index" on your configuration
- Wait for indexing to complete (first-time local model downloads may take a minute)

### 4. Query Documents
- Navigate to **Query & Test** tab
- Select a configuration
- (Optional) Select specific documents to search
- Enter your question
- Click "Ask Question"
- View answer, sources, and performance metrics

### 5. Compare Configurations
- Go to **Compare** tab
- Select 2+ configurations to compare
- Enter a test question
- Click "Compare"
- View side-by-side results with performance charts

## 🔧 Configuration Examples

### Local Setup (No API Keys)
```json
{
  "name": "Local Configuration",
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
    "top_k": 5,
    "similarity_threshold": null
  },
  "indexing": {
    "index_type": "in_memory"
  },
  "llm_model": "gpt-3.5-turbo"
}
```
*Note: Without API keys, the system will return relevant document excerpts instead of generated answers.*

### High-Quality Setup (Requires OpenAI API Key)
```json
{
  "name": "High Quality",
  "chunking": {
    "strategy": "semantic",
    "chunk_size": 1500,
    "chunk_overlap": 300
  },
  "embedding": {
    "model": "text-embedding-3-large"
  },
  "retrieval": {
    "method": "hybrid",
    "top_k": 5,
    "alpha": 0.7
  },
  "indexing": {
    "index_type": "faiss"
  },
  "llm_model": "gpt-4-turbo-preview"
}
```

### Fast & Efficient Setup
```json
{
  "name": "Fast Configuration",
  "chunking": {
    "strategy": "fixed_size",
    "chunk_size": 500,
    "chunk_overlap": 100
  },
  "embedding": {
    "model": "text-embedding-3-small"
  },
  "retrieval": {
    "method": "vector_similarity",
    "top_k": 3
  },
  "indexing": {
    "index_type": "in_memory"
  },
  "llm_model": "gpt-3.5-turbo"
}
```

## 🛠️ Technology Stack

### Frontend
- **React 18**: UI framework
- **Axios**: HTTP client
- **Recharts**: Data visualization
- **React Router**: Navigation

### Backend
- **FastAPI**: Web framework
- **Pydantic**: Data validation
- **uvicorn**: ASGI server

### ML/AI Libraries
- **OpenAI API**: Embeddings and GPT models
- **Anthropic API**: Claude models
- **sentence-transformers**: Local embedding models
- **FAISS**: Vector similarity search
- **ChromaDB**: Vector database
- **scikit-learn**: ML utilities
- **rank-bm25**: BM25 keyword search

### Document Processing
- **PyPDF2**: PDF parsing
- **python-docx**: Word document parsing
- Built-in support for TXT and Markdown

## 📁 Project Structure

```
RAG-Exploration/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── models/
│   │   └── schemas.py       # Pydantic models
│   ├── services/
│   │   ├── rag_manager.py   # Main orchestrator
│   │   ├── document_loader.py
│   │   ├── chunking_service.py
│   │   ├── embedding_service.py
│   │   ├── index_service.py
│   │   ├── retrieval_service.py
│   │   └── qa_service.py
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── components/      # React components
│   │   ├── services/
│   │   │   └── api.js       # API client
│   │   └── App.js
│   ├── package.json
│   └── public/
├── ARCHITECTURE.md          # Detailed architecture docs
├── README.md
└── .gitignore
```

## 🔐 Environment Variables

Create a `.env` file in the `backend/` directory:

```bash
# Optional: For OpenAI embeddings and GPT models
OPENAI_API_KEY=sk-your-key-here

# Optional: For Claude models
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

**Note**: The system works without API keys using local embedding models and fallback answer mode.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [LangChain](https://github.com/hwchase17/langchain) for inspiration
- [Sentence Transformers](https://www.sbert.net/) for local embeddings
- [FAISS](https://github.com/facebookresearch/faiss) for efficient vector search
- [FastAPI](https://fastapi.tiangolo.com/) for the excellent web framework

## 📧 Contact

Your Name - [@yourtwitter](https://twitter.com/yourtwitter)

Project Link: [https://github.com/yourusername/RAG-Exploration](https://github.com/yourusername/RAG-Exploration)

## 🗺️ Roadmap

- [ ] Add authentication and user management
- [ ] Support for more document formats (CSV, Excel, HTML)
- [ ] Advanced chunking strategies (hierarchical, sliding window)
- [ ] Multi-modal support (images, tables)
- [ ] Conversation history and context management
- [ ] Batch processing for large document sets
- [ ] Export/import configurations
- [ ] Automated evaluation with ground truth Q&A
- [ ] Docker deployment
- [ ] Cloud deployment guides (AWS, Azure, GCP)

## 💡 Use Cases

- **Document Q&A**: Build a chatbot for your documentation
- **Research Assistant**: Query across research papers and articles
- **Knowledge Base**: Internal company knowledge management
- **Legal/Contract Analysis**: Search and analyze legal documents
- **Education**: Interactive learning from textbooks and course materials
- **Customer Support**: Answer questions from product manuals

## 🐛 Troubleshooting

### Backend won't start
- Verify Python 3.8+ is installed: `python --version`
- Ensure all dependencies are installed: `pip install -r requirements.txt`
- Check that port 8000 is not in use

### Frontend won't start
- Verify Node.js 16+ is installed: `node --version`
- Clear cache and reinstall: `rm -rf node_modules && npm install`
- Check that port 3000 is not in use

### Queries return no results
- Ensure the index is built for the configuration
- Check that documents are uploaded
- Try removing similarity threshold (set to `null`)
- Verify embedding model downloaded successfully

### Out of memory errors
- Reduce chunk size in configuration
- Use FAISS or ChromaDB instead of in-memory index
- Process fewer documents at once

---

Made with ❤️ by [Your Name]
