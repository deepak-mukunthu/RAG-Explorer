from typing import List, Tuple, Optional
import numpy as np
from rank_bm25 import BM25Okapi
from sklearn.metrics.pairwise import cosine_similarity
from models.schemas import RetrievalConfig, RetrievalMethod, Chunk, EmbeddingConfig
from services.embedding_service import EmbeddingService


class RetrievalService:
    """Handles document retrieval with various methods"""

    def __init__(self, embedding_service: EmbeddingService):
        self.embedding_service = embedding_service

    def retrieve(
        self,
        query: str,
        chunks: List[Chunk],
        chunk_embeddings: List[List[float]],
        config: RetrievalConfig,
        embedding_config: EmbeddingConfig
    ) -> List[Tuple[Chunk, float]]:
        """Retrieve relevant chunks based on the specified method"""

        if config.method == RetrievalMethod.VECTOR_SIMILARITY:
            return self._retrieve_vector_similarity(
                query, chunks, chunk_embeddings, config, embedding_config
            )
        elif config.method == RetrievalMethod.BM25:
            return self._retrieve_bm25(query, chunks, config)
        elif config.method == RetrievalMethod.HYBRID:
            return self._retrieve_hybrid(
                query, chunks, chunk_embeddings, config, embedding_config
            )
        elif config.method == RetrievalMethod.RERANK:
            return self._retrieve_with_rerank(
                query, chunks, chunk_embeddings, config, embedding_config
            )
        else:
            raise ValueError(f"Unknown retrieval method: {config.method}")

    def _retrieve_vector_similarity(
        self,
        query: str,
        chunks: List[Chunk],
        chunk_embeddings: List[List[float]],
        config: RetrievalConfig,
        embedding_config: EmbeddingConfig
    ) -> List[Tuple[Chunk, float]]:
        """Retrieve using vector similarity"""

        # Embed the query
        query_embedding = self.embedding_service.embed_text(query, embedding_config)

        # Compute cosine similarities
        query_emb = np.array(query_embedding).reshape(1, -1)
        chunk_embs = np.array(chunk_embeddings)

        similarities = cosine_similarity(query_emb, chunk_embs)[0]

        # Get top-k results above threshold
        results = []
        for idx, score in enumerate(similarities):
            if config.similarity_threshold is None or score >= config.similarity_threshold:
                results.append((chunks[idx], float(score)))

        # Sort by score and take top-k
        results.sort(key=lambda x: x[1], reverse=True)
        return results[:config.top_k]

    def _retrieve_bm25(
        self,
        query: str,
        chunks: List[Chunk],
        config: RetrievalConfig
    ) -> List[Tuple[Chunk, float]]:
        """Retrieve using BM25 keyword search"""

        # Tokenize corpus
        corpus = [chunk.content.lower().split() for chunk in chunks]
        bm25 = BM25Okapi(corpus)

        # Tokenize query
        query_tokens = query.lower().split()

        # Get BM25 scores
        scores = bm25.get_scores(query_tokens)

        # Create results with normalized scores
        max_score = max(scores) if max(scores) > 0 else 1.0
        results = [
            (chunk, float(score / max_score))
            for chunk, score in zip(chunks, scores)
        ]

        # Sort by score and take top-k
        results.sort(key=lambda x: x[1], reverse=True)
        return results[:config.top_k]

    def _retrieve_hybrid(
        self,
        query: str,
        chunks: List[Chunk],
        chunk_embeddings: List[List[float]],
        config: RetrievalConfig,
        embedding_config: EmbeddingConfig
    ) -> List[Tuple[Chunk, float]]:
        """Hybrid retrieval combining vector similarity and BM25"""

        # Get vector similarity results
        vector_results = self._retrieve_vector_similarity(
            query, chunks, chunk_embeddings, config, embedding_config
        )
        vector_scores = {chunk.id: score for chunk, score in vector_results}

        # Get BM25 results
        bm25_results = self._retrieve_bm25(query, chunks, config)
        bm25_scores = {chunk.id: score for chunk, score in bm25_results}

        # Combine scores using alpha
        alpha = config.alpha if config.alpha is not None else 0.5
        all_chunk_ids = set(vector_scores.keys()) | set(bm25_scores.keys())

        combined_results = []
        for chunk in chunks:
            if chunk.id in all_chunk_ids:
                vector_score = vector_scores.get(chunk.id, 0.0)
                bm25_score = bm25_scores.get(chunk.id, 0.0)
                combined_score = alpha * vector_score + (1 - alpha) * bm25_score
                combined_results.append((chunk, combined_score))

        # Sort by combined score and take top-k
        combined_results.sort(key=lambda x: x[1], reverse=True)
        return combined_results[:config.top_k]

    def _retrieve_with_rerank(
        self,
        query: str,
        chunks: List[Chunk],
        chunk_embeddings: List[List[float]],
        config: RetrievalConfig,
        embedding_config: EmbeddingConfig
    ) -> List[Tuple[Chunk, float]]:
        """Retrieve with reranking (first retrieve more, then rerank)"""

        # First retrieve more candidates (2x top_k)
        initial_config = RetrievalConfig(
            method=RetrievalMethod.VECTOR_SIMILARITY,
            top_k=config.top_k * 2,
            similarity_threshold=config.similarity_threshold
        )

        initial_results = self._retrieve_vector_similarity(
            query, chunks, chunk_embeddings, initial_config, embedding_config
        )

        # Simple reranking: compute more precise similarity with query
        # In a production system, you'd use a cross-encoder model here
        query_embedding = self.embedding_service.embed_text(query, embedding_config)
        query_emb = np.array(query_embedding).reshape(1, -1)

        reranked_results = []
        for chunk, initial_score in initial_results:
            chunk_idx = next(i for i, c in enumerate(chunks) if c.id == chunk.id)
            chunk_emb = np.array(chunk_embeddings[chunk_idx]).reshape(1, -1)

            # More precise similarity computation
            rerank_score = float(cosine_similarity(query_emb, chunk_emb)[0][0])
            reranked_results.append((chunk, rerank_score))

        # Sort by reranked score and take top-k
        reranked_results.sort(key=lambda x: x[1], reverse=True)
        return reranked_results[:config.top_k]
