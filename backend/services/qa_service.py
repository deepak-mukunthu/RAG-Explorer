from typing import List, Optional
from openai import OpenAI
from anthropic import Anthropic
import os
from models.schemas import LLMModel, Chunk


class QAService:
    """Handles Q&A generation using LLMs"""

    def __init__(self):
        self.openai_client = None
        self.anthropic_client = None

        # Initialize clients if API keys are available
        openai_key = os.getenv('OPENAI_API_KEY')
        if openai_key:
            self.openai_client = OpenAI(api_key=openai_key)

        anthropic_key = os.getenv('ANTHROPIC_API_KEY')
        if anthropic_key:
            self.anthropic_client = Anthropic(api_key=anthropic_key)

    def generate_answer(
        self,
        query: str,
        retrieved_chunks: List[Chunk],
        model: LLMModel
    ) -> str:
        """Generate an answer based on retrieved chunks"""

        # Build context from retrieved chunks
        context = self._build_context(retrieved_chunks)

        # Generate answer using specified model
        try:
            if model in [LLMModel.GPT_4, LLMModel.GPT_35]:
                return self._generate_openai(query, context, model)
            elif model in [LLMModel.CLAUDE_3_OPUS, LLMModel.CLAUDE_3_SONNET]:
                return self._generate_anthropic(query, context, model)
            else:
                raise ValueError(f"Unknown LLM model: {model}")
        except ValueError as e:
            if "API key not configured" in str(e):
                # Fallback: return context without LLM processing
                return self._generate_fallback(query, retrieved_chunks, context)
            raise

    def _build_context(self, chunks: List[Chunk]) -> str:
        """Build context string from retrieved chunks"""
        context_parts = []

        for i, chunk in enumerate(chunks, 1):
            doc_name = chunk.metadata.get('document_filename', 'Unknown')
            context_parts.append(
                f"[Source {i}: {doc_name}]\n{chunk.content}\n"
            )

        return "\n".join(context_parts)

    def _generate_openai(self, query: str, context: str, model: LLMModel) -> str:
        """Generate answer using OpenAI API"""
        if not self.openai_client:
            raise ValueError("OpenAI API key not configured")

        model_map = {
            LLMModel.GPT_4: "gpt-4-turbo-preview",
            LLMModel.GPT_35: "gpt-3.5-turbo"
        }

        system_prompt = """You are a helpful assistant that answers questions based on the provided context.

Instructions:
- Answer the question using only the information from the provided context
- If the context doesn't contain enough information to answer the question, say so
- Be concise but thorough
- Cite sources when relevant by mentioning the source number (e.g., "According to Source 1...")
"""

        user_prompt = f"""Context:
{context}

Question: {query}

Answer:"""

        response = self.openai_client.chat.completions.create(
            model=model_map[model],
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7,
            max_tokens=1000
        )

        return response.choices[0].message.content

    def _generate_anthropic(self, query: str, context: str, model: LLMModel) -> str:
        """Generate answer using Anthropic API"""
        if not self.anthropic_client:
            raise ValueError("Anthropic API key not configured")

        model_map = {
            LLMModel.CLAUDE_3_OPUS: "claude-3-opus-20240229",
            LLMModel.CLAUDE_3_SONNET: "claude-3-5-sonnet-20241022"
        }

        prompt = f"""You are a helpful assistant that answers questions based on the provided context.

Instructions:
- Answer the question using only the information from the provided context
- If the context doesn't contain enough information to answer the question, say so
- Be concise but thorough
- Cite sources when relevant by mentioning the source number (e.g., "According to Source 1...")

Context:
{context}

Question: {query}

Answer:"""

        response = self.anthropic_client.messages.create(
            model=model_map[model],
            max_tokens=1000,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        return response.content[0].text

    def _generate_fallback(self, query: str, chunks: List[Chunk], context: str) -> str:
        """Generate a simple answer without LLM API (when no API key is configured)"""
        if not chunks:
            return "No relevant information found in the documents."

        answer_parts = [
            "⚠️ NOTE: Running in local mode without LLM API. Showing retrieved content:",
            "",
            f"**Query:** {query}",
            "",
            "**Relevant excerpts from your documents:**",
            ""
        ]

        for i, chunk in enumerate(chunks, 1):
            doc_name = chunk.metadata.get('document_filename', 'Unknown')
            answer_parts.append(f"**[Source {i}: {doc_name}]**")
            answer_parts.append(chunk.content[:500] + "..." if len(chunk.content) > 500 else chunk.content)
            answer_parts.append("")

        answer_parts.append("---")
        answer_parts.append("💡 To get AI-generated answers, add OPENAI_API_KEY or ANTHROPIC_API_KEY to backend/.env")

        return "\n".join(answer_parts)
