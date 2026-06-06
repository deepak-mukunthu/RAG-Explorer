from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import uuid
import io
from pypdf import PdfReader

app = FastAPI(title="RAG Exploration Platform", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001", "http://127.0.0.1:3000", "http://127.0.0.1:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage for demo
documents_storage = []
configs_storage = []

@app.get("/")
def root():
    return {
        "message": "RAG Exploration Platform API",
        "version": "1.0.0",
        "status": "running",
        "note": "This is a simplified demo version. Install all dependencies for full features."
    }

@app.get("/health")
def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):
    """Upload a document"""
    try:
        # Read file content
        content = await file.read()
        file_ext = file.filename.split('.')[-1].lower()
        text_content = ""

        # Extract text based on file type
        if file_ext == 'pdf':
            try:
                # Extract text from PDF
                pdf_file = io.BytesIO(content)
                pdf_reader = PdfReader(pdf_file)
                text_parts = []
                for page in pdf_reader.pages:
                    text = page.extract_text()
                    if text:
                        text_parts.append(text)
                text_content = "\n\n".join(text_parts)
                if not text_content.strip():
                    text_content = f"PDF uploaded but no text could be extracted from {file.filename}"
            except Exception as e:
                text_content = f"Error extracting PDF text: {str(e)}"
        elif file_ext in ['txt', 'md']:
            try:
                text_content = content.decode('utf-8')
            except:
                text_content = f"Could not decode text from {file.filename}"
        else:
            # For other file types
            try:
                text_content = content.decode('utf-8')
            except:
                text_content = f"Binary content from {file.filename} ({len(content)} bytes)"

        # Create document object
        doc = {
            "id": str(uuid.uuid4()),
            "filename": file.filename,
            "file_type": file_ext,
            "size_bytes": len(content),
            "upload_date": datetime.now().isoformat(),
            "content": text_content
        }

        # Store in memory
        documents_storage.append(doc)

        return doc
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/documents")
def get_documents():
    # Return stored documents or demo data if none
    if documents_storage:
        return documents_storage

    return [{
        "id": "demo-1",
        "filename": "sample_rag_overview.md",
        "file_type": "md",
        "size_bytes": 12345,
        "upload_date": "2024-06-06T08:00:00",
        "content": "Sample RAG document content..."
    }]

@app.delete("/documents/{document_id}")
def delete_document(document_id: str):
    """Delete a document"""
    global documents_storage
    documents_storage = [d for d in documents_storage if d["id"] != document_id]
    return {"message": "Document deleted successfully"}

@app.post("/configs")
def create_config(config: dict):
    """Create a new configuration"""
    config["id"] = str(uuid.uuid4())
    config["created_at"] = datetime.now().isoformat()
    configs_storage.append(config)
    return config

@app.get("/configs")
def get_configs():
    # Return stored configs or demo data if none
    if configs_storage:
        return configs_storage

    return [{
        "id": "demo-config-1",
        "name": "Demo Configuration",
        "description": "Example RAG configuration",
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
        "llm_model": "gpt-3.5-turbo",
        "created_at": "2024-06-06T08:00:00"
    }]

@app.delete("/configs/{config_id}")
def delete_config(config_id: str):
    """Delete a configuration"""
    global configs_storage
    configs_storage = [c for c in configs_storage if c["id"] != config_id]
    return {"message": "Configuration deleted successfully"}

@app.post("/configs/{config_id}/build-index")
def build_index(config_id: str):
    """Build index (demo - just returns success)"""
    return {"message": "Index built successfully (demo mode)"}

@app.get("/chunks")
def get_chunks():
    """Get all chunks from all documents for exploration"""
    all_chunks = []

    for doc in documents_storage:
        # Split document into chunks (sentences for demo)
        content = doc.get("content", "")
        sentences = re.split(r'[.!?]\s+', content)

        for idx, sentence in enumerate(sentences):
            if sentence.strip():
                all_chunks.append({
                    "id": f"{doc['id']}-{idx}",
                    "document_id": doc["id"],
                    "document_name": doc["filename"],
                    "chunk_index": idx,
                    "content": sentence.strip(),
                    "length": len(sentence.strip()),
                    "strategy": "sentence-based (demo)"
                })

    return {
        "chunks": all_chunks,
        "total_chunks": len(all_chunks),
        "total_documents": len(documents_storage)
    }

@app.get("/chunks/document/{document_id}")
def get_document_chunks(document_id: str):
    """Get chunks for a specific document"""
    doc = next((d for d in documents_storage if d["id"] == document_id), None)

    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")

    content = doc.get("content", "")
    sentences = re.split(r'[.!?]\s+', content)

    chunks = []
    for idx, sentence in enumerate(sentences):
        if sentence.strip():
            chunks.append({
                "id": f"{doc['id']}-{idx}",
                "document_id": doc["id"],
                "document_name": doc["filename"],
                "chunk_index": idx,
                "content": sentence.strip(),
                "length": len(sentence.strip()),
                "strategy": "sentence-based (demo)"
            })

    return {
        "document": doc,
        "chunks": chunks,
        "total_chunks": len(chunks)
    }

@app.post("/query")
def query(request: dict):
    """Query endpoint with basic keyword-based retrieval"""
    import time
    import re

    start_time = time.time()
    query_text = request.get("query", "").lower()
    document_ids = request.get("document_ids")

    # Get documents to search
    docs_to_search = documents_storage if documents_storage else []
    if document_ids:
        docs_to_search = [d for d in docs_to_search if d["id"] in document_ids]

    if not docs_to_search:
        return {
            "answer": "No documents available to search. Please upload documents first.",
            "retrieved_chunks": [],
            "config_used": {},
            "response_time_ms": (time.time() - start_time) * 1000,
            "metadata": {"num_chunks_searched": 0, "num_retrieved": 0}
        }

    # Simple keyword-based retrieval
    query_keywords = set(re.findall(r'\w+', query_text))
    retrieved_chunks = []

    for doc in docs_to_search:
        content = doc.get("content", "")
        # Split into sentences/chunks
        sentences = re.split(r'[.!?]\s+', content)

        for idx, sentence in enumerate(sentences):
            if not sentence.strip():
                continue

            sentence_lower = sentence.lower()
            # Count matching keywords
            matches = sum(1 for keyword in query_keywords if keyword in sentence_lower)

            if matches > 0:
                score = matches / len(query_keywords) if query_keywords else 0
                retrieved_chunks.append({
                    "chunk": {
                        "id": f"{doc['id']}-{idx}",
                        "document_id": doc["id"],
                        "content": sentence.strip(),
                        "chunk_index": idx,
                        "metadata": {
                            "document_filename": doc["filename"],
                            "document_type": doc["file_type"]
                        }
                    },
                    "score": score,
                    "document_filename": doc["filename"]
                })

    # Sort by score and take top 5
    retrieved_chunks.sort(key=lambda x: x["score"], reverse=True)
    top_chunks = retrieved_chunks[:5]

    # Generate concise, human-readable answer
    if top_chunks:
        query_lower = request.get('query', '').lower()
        all_text = " ".join([chunk_data['chunk']['content'] for chunk_data in top_chunks[:3]])

        # Clean up the text - remove extra whitespace
        all_text = re.sub(r'\s+', ' ', all_text).strip()

        # Question-specific formatting
        if 'who is' in query_lower or 'who are' in query_lower:
            # Extract name from query
            name_match = re.search(r'who is ([a-zA-Z\s]+)', query_lower, re.IGNORECASE)
            name = name_match.group(1).strip() if name_match else "This person"

            # Look for key details: location, email, objective, role
            location = re.search(r'([A-Z][a-z]+,\s*[A-Z]{2}\s*\d{5})', all_text)
            email = re.search(r'([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})', all_text)
            objective = re.search(r'Objective[:\s]+([^.!?]+[.!?])', all_text, re.IGNORECASE)

            answer_parts = [f"{name.title()} is"]

            # Add role/objective if found
            if objective:
                obj_text = objective.group(1).strip()
                # Simplify objective
                if 'pursuing' in obj_text.lower() or 'seeking' in obj_text.lower():
                    answer_parts.append(f"seeking {obj_text.split('for')[-1].strip() if 'for' in obj_text else obj_text}")
                else:
                    answer_parts.append(obj_text[:100])
            else:
                answer_parts.append("a student")

            # Add location if found
            if location:
                answer_parts.append(f"from {location.group(1)}")

            answer = " ".join(answer_parts) + "."

        elif 'what' in query_lower:
            # For "what" questions, extract relevant facts
            sentences = re.split(r'[.!?]\s+', all_text)
            # Find sentences with query keywords
            relevant = [s for s in sentences if any(kw in s.lower() for kw in query_keywords)][:2]
            answer = ". ".join(relevant[:2]) + "." if relevant else sentences[0][:200] + "..."

        elif 'where' in query_lower:
            # Look for location information
            location = re.search(r'[A-Z][a-z]+,\s*[A-Z]{2}\s*\d{5}', all_text)
            if location:
                answer = f"Located at {location.group(0)}."
            else:
                answer = all_text[:150] + "..."

        elif 'when' in query_lower:
            # Look for dates or time references
            dates = re.findall(r'\d{4}|\b(January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4}', all_text)
            if dates:
                answer = f"Related to: {', '.join(dates[:3])}. " + all_text[:100] + "..."
            else:
                answer = all_text[:150] + "..."
        else:
            # Generic: return most relevant sentence
            sentences = re.split(r'[.!?]\s+', all_text)
            # Score sentences by keyword matches
            scored = [(s, sum(1 for kw in query_keywords if kw in s.lower())) for s in sentences]
            scored.sort(key=lambda x: x[1], reverse=True)
            best = [s for s, score in scored if score > 0][:2]
            answer = ". ".join(best) + "." if best else sentences[0][:200] + "..."

        # Ensure answer isn't too long (max 400 chars)
        if len(answer) > 400:
            answer = answer[:397] + "..."

    else:
        answer = f"I couldn't find relevant information for '{request.get('query')}' in the uploaded documents."

    response_time = (time.time() - start_time) * 1000

    return {
        "answer": answer,
        "retrieved_chunks": top_chunks,
        "config_used": request.get("config_id", {}),
        "response_time_ms": response_time,
        "metadata": {
            "num_chunks_searched": sum(len(re.split(r'[.!?]\s+', d.get("content", ""))) for d in docs_to_search),
            "num_retrieved": len(top_chunks)
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
