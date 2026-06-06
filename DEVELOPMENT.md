# Development Guide

## Development Setup

### Backend Development

```bash
cd backend
source venv/bin/activate
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The `--reload` flag enables auto-reload on code changes.

### Frontend Development

```bash
cd frontend
npm start
```

React development server with hot reload on port 3000.

## Common Tasks

### Adding a New Chunking Strategy

1. **Add enum value** in [backend/models/schemas.py](backend/models/schemas.py):
```python
class ChunkingStrategy(str, Enum):
    # ... existing strategies
    MY_STRATEGY = "my_strategy"
```

2. **Implement method** in [backend/services/chunking_service.py](backend/services/chunking_service.py):
```python
@staticmethod
def _chunk_my_strategy(document: Document, config: ChunkingConfig) -> List[Chunk]:
    # Your implementation
    pass
```

3. **Update router** in `chunk_document()`:
```python
elif config.strategy == ChunkingStrategy.MY_STRATEGY:
    return ChunkingService._chunk_my_strategy(document, config)
```

4. **Update frontend** in [frontend/src/pages/ConfigurationsPage.js](frontend/src/pages/ConfigurationsPage.js):
```jsx
<option value="my_strategy">My Strategy</option>
```

### Adding a New Embedding Model

1. **Add to enum** in schemas.py
2. **Implement in** embedding_service.py:
   - Add to `embed_texts()` router
   - Implement embedding method
   - Update `get_embedding_dimension()`
3. **Update frontend** dropdown in ConfigurationsPage.js

### Adding a New API Endpoint

1. **Create endpoint** in [backend/main.py](backend/main.py):
```python
@app.get("/my-endpoint")
async def my_endpoint():
    return {"message": "Hello"}
```

2. **Add API method** in [frontend/src/services/api.js](frontend/src/services/api.js):
```javascript
export const myEndpoint = async () => {
  const response = await api.get('/my-endpoint');
  return response.data;
};
```

3. **Use in component**:
```javascript
import { myEndpoint } from '../services/api';
const data = await myEndpoint();
```

## Testing

### Backend Testing

Create test files in `backend/tests/`:

```bash
# Install pytest
pip install pytest pytest-asyncio

# Run tests
pytest

# With coverage
pytest --cov=services
```

Example test:
```python
# tests/test_chunking.py
from services.chunking_service import ChunkingService
from models.schemas import Document, ChunkingConfig, ChunkingStrategy

def test_recursive_chunking():
    doc = Document(
        id="test",
        filename="test.txt",
        content="This is a test document. " * 100,
        file_type="txt",
        upload_date="2024-01-01",
        size_bytes=1000
    )
    
    config = ChunkingConfig(
        strategy=ChunkingStrategy.RECURSIVE,
        chunk_size=100,
        chunk_overlap=20
    )
    
    chunks = ChunkingService.chunk_document(doc, config)
    assert len(chunks) > 0
    assert all(len(c.content) <= 120 for c in chunks)
```

### Frontend Testing

```bash
cd frontend
npm test
```

## Debugging

### Backend Debugging

Add debug logging:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

logger.debug(f"Processing document: {document.id}")
```

Use Python debugger:
```python
import pdb; pdb.set_trace()
```

### Frontend Debugging

Use React DevTools browser extension.

Add console logs:
```javascript
console.log('Config:', config);
console.table(documents);
```

## API Documentation

### View Interactive API Docs

Once backend is running:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Example API Calls

#### Upload Document
```bash
curl -X POST "http://localhost:8000/documents/upload" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@sample_documents/rag_overview.md"
```

#### Create Configuration
```bash
curl -X POST "http://localhost:8000/configs" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test Config",
    "description": "A test configuration",
    "chunking": {
      "strategy": "recursive",
      "chunk_size": 1000,
      "chunk_overlap": 200
    },
    "embedding": {
      "model": "openai-ada-002"
    },
    "retrieval": {
      "method": "vector_similarity",
      "top_k": 5,
      "similarity_threshold": 0.7
    },
    "indexing": {
      "index_type": "faiss"
    },
    "llm_model": "gpt-3.5-turbo"
  }'
```

#### Query
```bash
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is RAG?",
    "config_id": "your-config-id"
  }'
```

## Environment Variables

### Backend (.env)

```bash
# Required
OPENAI_API_KEY=sk-...

# Optional
ANTHROPIC_API_KEY=sk-ant-...

# Development
DEBUG=true
LOG_LEVEL=DEBUG
```

### Frontend (.env.local)

```bash
REACT_APP_API_URL=http://localhost:8000
```

## Performance Optimization

### Backend

1. **Use async/await** for I/O operations
2. **Batch embeddings** instead of one-at-a-time
3. **Cache embeddings** for repeated chunks
4. **Use FAISS GPU** for large-scale indexing
5. **Implement connection pooling** for databases

### Frontend

1. **Lazy load** pages with React.lazy()
2. **Debounce** search inputs
3. **Virtualize** long lists
4. **Memoize** expensive computations
5. **Optimize images** and assets

## Code Style

### Backend (Python)

Follow PEP 8:
```bash
# Install formatters
pip install black flake8 mypy

# Format code
black .

# Check style
flake8 .

# Type check
mypy .
```

### Frontend (JavaScript)

Use ESLint and Prettier:
```bash
npm install --save-dev eslint prettier

# Format
npx prettier --write src/

# Lint
npx eslint src/
```

## Deployment

### Backend (Production)

Use Gunicorn with Uvicorn workers:
```bash
pip install gunicorn
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker
```

### Frontend (Production)

Build optimized bundle:
```bash
cd frontend
npm run build
# Serve from build/ directory
```

### Docker

Create Dockerfile for backend:
```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0"]
```

Create docker-compose.yml:
```yaml
version: '3.8'
services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
  
  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    depends_on:
      - backend
```

## Troubleshooting

### "Module not found" errors
```bash
# Backend
pip install -r requirements.txt

# Frontend
cd frontend && npm install
```

### CORS errors
Check CORS middleware in [main.py](backend/main.py) includes frontend URL.

### Memory errors with large documents
- Reduce chunk size
- Process documents in batches
- Use streaming for large files

### Slow indexing
- Use smaller embedding models
- Reduce number of documents
- Use FAISS instead of in-memory

## Useful Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [LangChain Docs](https://python.langchain.com/)
- [FAISS Wiki](https://github.com/facebookresearch/faiss/wiki)
- [Sentence Transformers](https://www.sbert.net/)
- [OpenAI API Docs](https://platform.openai.com/docs)
- [Anthropic API Docs](https://docs.anthropic.com/)

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes
4. Add tests
5. Run tests and linters
6. Commit: `git commit -m "Add feature"`
7. Push: `git push origin feature-name`
8. Create a Pull Request

## License

MIT License - feel free to use this project for learning and commercial purposes.
