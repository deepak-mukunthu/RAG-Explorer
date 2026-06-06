from fastapi import FastAPI, UploadFile, File, HTTPException, Form
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
import os
import shutil
from dotenv import load_dotenv

from models.schemas import (
    RAGConfig, QueryRequest, QueryResponse,
    ComparisonRequest, ComparisonResponse, Document
)
from services.rag_manager import RAGManager

# Load environment variables
load_dotenv()

app = FastAPI(title="RAG Exploration Platform", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize RAG Manager
rag_manager = RAGManager()

# Temporary upload directory
UPLOAD_DIR = "./data/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.get("/")
def root():
    return {"message": "RAG Exploration Platform API", "version": "1.0.0"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


# Document endpoints
@app.post("/documents/upload", response_model=Document)
async def upload_document(file: UploadFile = File(...)):
    """Upload a document"""
    try:
        # Save uploaded file temporarily
        file_path = os.path.join(UPLOAD_DIR, file.filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Process document
        document = rag_manager.add_document(file_path, file.filename)

        # Clean up temp file
        os.remove(file_path)

        return document
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/documents", response_model=List[Document])
def get_documents():
    """Get all documents"""
    return rag_manager.get_documents()


@app.get("/documents/{document_id}", response_model=Document)
def get_document(document_id: str):
    """Get a specific document"""
    document = rag_manager.get_document(document_id)
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    return document


@app.delete("/documents/{document_id}")
def delete_document(document_id: str):
    """Delete a document"""
    rag_manager.delete_document(document_id)
    return {"message": "Document deleted successfully"}


# Configuration endpoints
@app.post("/configs", response_model=RAGConfig)
def create_config(config: RAGConfig):
    """Create a new RAG configuration"""
    try:
        return rag_manager.create_config(config)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/configs", response_model=List[RAGConfig])
def get_configs():
    """Get all configurations"""
    return rag_manager.get_configs()


@app.get("/configs/{config_id}", response_model=RAGConfig)
def get_config(config_id: str):
    """Get a specific configuration"""
    config = rag_manager.get_config(config_id)
    if not config:
        raise HTTPException(status_code=404, detail="Configuration not found")
    return config


@app.delete("/configs/{config_id}")
def delete_config(config_id: str):
    """Delete a configuration"""
    rag_manager.delete_config(config_id)
    return {"message": "Configuration deleted successfully"}


# Index endpoints
@app.post("/configs/{config_id}/build-index")
def build_index(config_id: str, document_ids: Optional[List[str]] = None):
    """Build index for a configuration"""
    try:
        rag_manager.build_index(config_id, document_ids)
        return {"message": "Index built successfully"}
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


# Query endpoints
@app.post("/query", response_model=QueryResponse)
def query(request: QueryRequest):
    """Query the RAG system"""
    try:
        return rag_manager.query(request)
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/compare", response_model=ComparisonResponse)
def compare_configs(request: ComparisonRequest):
    """Compare multiple configurations"""
    try:
        return rag_manager.compare_configs(request)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# Chunks endpoints
@app.get("/configs/{config_id}/chunks")
def get_chunks(config_id: str):
    """Get all chunks for a configuration"""
    try:
        chunks = rag_manager.get_chunks(config_id)
        if chunks is None:
            raise HTTPException(status_code=404, detail="No chunks found. Index may not be built yet.")
        return chunks
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
