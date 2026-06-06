# Quick Start Guide

## Prerequisites

- Python 3.8+
- Node.js 16+
- OpenAI API key (for OpenAI embeddings/LLMs)
- Anthropic API key (optional, for Claude models)

## Installation

### Option 1: Using the setup script

```bash
./setup.sh
```

### Option 2: Manual setup

#### Backend

```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env and add your API keys
```

#### Frontend

```bash
cd frontend
npm install
```

## Configuration

Edit `backend/.env` and add your API keys:

```
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
```

## Running the Application

### Start Backend

```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
uvicorn main:app --reload
```

Backend will run on: http://localhost:8000

### Start Frontend

```bash
cd frontend
npm start
```

Frontend will run on: http://localhost:3000

## Usage Workflow

### 1. Upload Documents

- Navigate to the **Documents** tab
- Click "Choose File" and select a document (PDF, TXT, MD, or DOCX)
- Click "Upload"
- Your documents are now available for indexing

### 2. Create RAG Configurations

- Go to the **Configurations** tab
- Click "Create Configuration"
- Configure your RAG strategy:
  - **Chunking Strategy**: How to split documents
    - `fixed_size`: Fixed character chunks
    - `recursive`: Smart splitting at paragraph/sentence boundaries
    - `semantic`: Split by semantic units (paragraphs)
    - `sentence`: Split by sentences
  - **Chunk Size**: Number of characters per chunk (100-4000)
  - **Embedding Model**: 
    - OpenAI models (ada-002, text-embedding-3-small/large)
    - Sentence Transformers (local, no API needed)
  - **Retrieval Method**:
    - `vector_similarity`: Cosine similarity search
    - `bm25`: Keyword-based search
    - `hybrid`: Combine vector + BM25
    - `rerank`: Two-stage retrieval with reranking
  - **Top K**: Number of chunks to retrieve (1-20)
  - **Index Type**:
    - `faiss`: Fast vector similarity (Facebook AI)
    - `chroma`: Persistent vector DB
    - `in_memory`: Simple in-memory storage
  - **LLM Model**: GPT-3.5, GPT-4, Claude 3 Opus/Sonnet

### 3. Build Index

- After creating a configuration, click "Build Index"
- This processes all documents with your chosen strategy
- Wait for confirmation (may take a few seconds)

### 4. Query & Test

- Go to the **Query & Test** tab
- Select a configuration
- (Optional) Select specific documents to search
- Enter your question
- Click "Ask Question"
- View the answer, retrieved sources, and performance metrics

### 5. Compare Configurations

- Go to the **Compare** tab
- Select 2 or more configurations to compare
- Enter a test question
- Click "Compare"
- View side-by-side answers, performance charts, and metrics

## Example Configurations to Try

### Configuration 1: Fast & Efficient
- Chunking: Recursive, 800 chars, 150 overlap
- Embedding: text-embedding-3-small
- Retrieval: Vector similarity, top_k=3
- Index: FAISS
- LLM: GPT-3.5 Turbo

### Configuration 2: High Quality
- Chunking: Semantic, 1500 chars, 300 overlap
- Embedding: text-embedding-3-large
- Retrieval: Hybrid, top_k=5, alpha=0.7
- Index: ChromaDB
- LLM: GPT-4 Turbo

### Configuration 3: Local & Private
- Chunking: Sentence, 1000 chars, 200 overlap
- Embedding: sentence-transformers/all-mpnet-base-v2
- Retrieval: BM25, top_k=5
- Index: In-Memory
- LLM: Claude 3.5 Sonnet

## Tips

1. **Start with recursive chunking** - It's the most versatile
2. **Use smaller chunks for Q&A** - Better precision for specific questions
3. **Use larger chunks for summarization** - More context
4. **Try hybrid retrieval** - Often beats pure vector or BM25
5. **Compare configurations** - Find what works best for your data
6. **Monitor response times** - Balance speed vs accuracy

## Troubleshooting

### Backend won't start
- Check that all dependencies are installed: `pip list`
- Verify Python version: `python --version` (need 3.8+)
- Check API keys in `.env`

### Frontend won't start
- Check Node version: `node --version` (need 16+)
- Clear cache: `rm -rf node_modules && npm install`

### Errors when querying
- Make sure you've built the index for the configuration
- Verify API keys are correct
- Check backend logs for detailed error messages

### Out of memory errors
- Reduce chunk size or use smaller embedding models
- Use FAISS or ChromaDB instead of in-memory for large datasets

## Next Steps

- Experiment with different configurations
- Upload domain-specific documents
- Fine-tune retrieval parameters
- Compare performance across strategies
- Use insights to optimize your production RAG system
