from typing import List, Optional
import os
import pickle
import numpy as np
from models.schemas import IndexConfig, IndexType, Chunk


class IndexService:
    """Handles vector index creation and management"""

    def __init__(self, storage_path: str = "./data/indexes"):
        self.storage_path = storage_path
        os.makedirs(storage_path, exist_ok=True)

        # In-memory storage for indexes
        self.indexes = {}

    def create_index(self, config_id: str, config: IndexConfig, dimension: int):
        """Create a new index based on the configuration"""

        if config.index_type == IndexType.FAISS:
            try:
                import faiss
                # Create a flat L2 index for simplicity
                index = faiss.IndexFlatL2(dimension)
                self.indexes[config_id] = {
                    'type': 'faiss',
                    'index': index,
                    'dimension': dimension
                }
            except ImportError:
                # Fallback to in-memory if FAISS not available
                print("FAISS not available, falling back to in-memory index")
                self._create_in_memory_index(config_id, dimension)

        elif config.index_type == IndexType.CHROMA:
            try:
                import chromadb
                client = chromadb.Client()
                collection = client.create_collection(name=f"config_{config_id}")
                self.indexes[config_id] = {
                    'type': 'chroma',
                    'collection': collection,
                    'dimension': dimension
                }
            except ImportError:
                # Fallback to in-memory if ChromaDB not available
                print("ChromaDB not available, falling back to in-memory index")
                self._create_in_memory_index(config_id, dimension)

        elif config.index_type == IndexType.IN_MEMORY:
            self._create_in_memory_index(config_id, dimension)
        else:
            raise ValueError(f"Unknown index type: {config.index_type}")

    def _create_in_memory_index(self, config_id: str, dimension: int):
        """Create a simple in-memory index"""
        self.indexes[config_id] = {
            'type': 'in_memory',
            'vectors': [],
            'dimension': dimension
        }

    def add_vectors(
        self,
        config_id: str,
        config: IndexConfig,
        chunks: List[Chunk],
        embeddings: List[List[float]]
    ):
        """Add vectors to the index"""

        if config_id not in self.indexes:
            raise ValueError(f"Index {config_id} not found. Create it first.")

        index_data = self.indexes[config_id]
        index_type = index_data['type']

        if index_type == 'faiss':
            # Add vectors to FAISS index
            vectors = np.array(embeddings).astype('float32')
            index_data['index'].add(vectors)

        elif index_type == 'chroma':
            # Add to ChromaDB collection
            collection = index_data['collection']
            ids = [chunk.id for chunk in chunks]
            metadatas = [
                {
                    'document_id': chunk.document_id,
                    'content': chunk.content[:1000]  # Limit metadata size
                }
                for chunk in chunks
            ]
            collection.add(
                ids=ids,
                embeddings=embeddings,
                metadatas=metadatas
            )

        elif index_type == 'in_memory':
            # Store in memory
            index_data['vectors'] = embeddings
            index_data['chunks'] = chunks

    def save_index(self, config_id: str, config: IndexConfig):
        """Save the index to disk"""

        if config_id not in self.indexes:
            return

        index_data = self.indexes[config_id]
        index_type = index_data['type']
        index_path = os.path.join(self.storage_path, config_id)

        if index_type == 'faiss':
            try:
                import faiss
                faiss.write_index(index_data['index'], f"{index_path}.faiss")
            except Exception as e:
                print(f"Error saving FAISS index: {e}")

        elif index_type == 'chroma':
            # ChromaDB handles persistence automatically
            pass

        elif index_type == 'in_memory':
            # Save to pickle file (safe for local development)
            with open(f"{index_path}.pkl", 'wb') as f:
                pickle.dump({
                    'vectors': index_data['vectors'],
                    'chunks': index_data.get('chunks', []),
                    'dimension': index_data['dimension']
                }, f)

    def load_index(self, config_id: str, config: IndexConfig) -> bool:
        """Load an index from disk"""

        index_path = os.path.join(self.storage_path, config_id)

        if config.index_type == IndexType.FAISS:
            faiss_path = f"{index_path}.faiss"
            if os.path.exists(faiss_path):
                try:
                    import faiss
                    index = faiss.read_index(faiss_path)
                    self.indexes[config_id] = {
                        'type': 'faiss',
                        'index': index,
                        'dimension': index.d
                    }
                    return True
                except Exception as e:
                    print(f"Error loading FAISS index: {e}")
                    return False

        elif config.index_type == IndexType.CHROMA:
            # ChromaDB collections are persistent by default
            try:
                import chromadb
                client = chromadb.Client()
                collection = client.get_collection(name=f"config_{config_id}")
                self.indexes[config_id] = {
                    'type': 'chroma',
                    'collection': collection
                }
                return True
            except Exception as e:
                print(f"Error loading ChromaDB collection: {e}")
                return False

        elif config.index_type == IndexType.IN_MEMORY:
            pkl_path = f"{index_path}.pkl"
            if os.path.exists(pkl_path):
                with open(pkl_path, 'rb') as f:
                    data = pickle.load(f)
                    self.indexes[config_id] = {
                        'type': 'in_memory',
                        'vectors': data['vectors'],
                        'chunks': data.get('chunks', []),
                        'dimension': data['dimension']
                    }
                return True

        return False

    def delete_index(self, config_id: str):
        """Delete an index"""

        if config_id in self.indexes:
            del self.indexes[config_id]

        # Delete from disk
        index_path = os.path.join(self.storage_path, config_id)
        for ext in ['.faiss', '.pkl']:
            file_path = f"{index_path}{ext}"
            if os.path.exists(file_path):
                os.remove(file_path)
