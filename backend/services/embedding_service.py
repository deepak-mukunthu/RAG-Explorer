from typing import List
import numpy as np
from openai import OpenAI
from sentence_transformers import SentenceTransformer
from models.schemas import EmbeddingConfig, EmbeddingModel
import os


class EmbeddingService:
    """Handles text embedding with various models"""

    def __init__(self):
        self.openai_client = None
        self.sentence_transformers = {}

        # Initialize OpenAI client if API key is available
        api_key = os.getenv('OPENAI_API_KEY')
        if api_key:
            self.openai_client = OpenAI(api_key=api_key)

    def embed_texts(self, texts: List[str], config: EmbeddingConfig) -> List[List[float]]:
        """Embed a list of texts using the specified model"""

        if config.model in [EmbeddingModel.OPENAI_ADA, EmbeddingModel.OPENAI_SMALL, EmbeddingModel.OPENAI_LARGE]:
            return self._embed_openai(texts, config.model)
        elif "sentence-transformers" in config.model:
            return self._embed_sentence_transformer(texts, config.model)
        else:
            raise ValueError(f"Unknown embedding model: {config.model}")

    def embed_text(self, text: str, config: EmbeddingConfig) -> List[float]:
        """Embed a single text"""
        return self.embed_texts([text], config)[0]

    def _embed_openai(self, texts: List[str], model: str) -> List[List[float]]:
        """Embed texts using OpenAI API"""
        if not self.openai_client:
            raise ValueError(
                "OpenAI API key not configured. Please add your OPENAI_API_KEY to backend/.env file. "
                "Alternatively, create a configuration using a local Sentence Transformer model "
                "(e.g., 'sentence-transformers/all-mpnet-base-v2') which doesn't require an API key."
            )

        # Map enum to actual model name
        model_map = {
            EmbeddingModel.OPENAI_ADA: "text-embedding-ada-002",
            EmbeddingModel.OPENAI_SMALL: "text-embedding-3-small",
            EmbeddingModel.OPENAI_LARGE: "text-embedding-3-large"
        }

        actual_model = model_map.get(model, model)

        response = self.openai_client.embeddings.create(
            input=texts,
            model=actual_model
        )

        return [item.embedding for item in response.data]

    def _embed_sentence_transformer(self, texts: List[str], model: str) -> List[List[float]]:
        """Embed texts using Sentence Transformers"""
        # Extract model name from enum value
        model_name = model.split('/')[-1] if '/' in model else model
        full_model_name = f"sentence-transformers/{model_name}" if not model.startswith('sentence-transformers/') else model

        # Cache the model
        if full_model_name not in self.sentence_transformers:
            self.sentence_transformers[full_model_name] = SentenceTransformer(model_name)

        model_obj = self.sentence_transformers[full_model_name]
        embeddings = model_obj.encode(texts, convert_to_tensor=False)

        # Convert to list of lists
        if isinstance(embeddings, np.ndarray):
            return embeddings.tolist()
        return embeddings

    def get_embedding_dimension(self, config: EmbeddingConfig) -> int:
        """Get the dimension of embeddings for a given model"""
        dimension_map = {
            EmbeddingModel.OPENAI_ADA: 1536,
            EmbeddingModel.OPENAI_SMALL: 1536,
            EmbeddingModel.OPENAI_LARGE: 3072,
            EmbeddingModel.SENTENCE_TRANSFORMER: 384,
            EmbeddingModel.SENTENCE_TRANSFORMER_LARGE: 768
        }

        return dimension_map.get(config.model, 384)
