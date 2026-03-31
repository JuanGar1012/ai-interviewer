from __future__ import annotations

import hashlib
import logging
from typing import Protocol

import numpy as np

logger = logging.getLogger(__name__)


class EmbeddingsClient(Protocol):
    def embed_documents(self, texts: list[str]) -> np.ndarray: ...

    def embed_query(self, text: str) -> np.ndarray: ...


class HashingEmbeddingsClient:
    def __init__(self, dims: int = 384) -> None:
        self.dims = dims

    def _embed(self, text: str) -> np.ndarray:
        vector = np.zeros(self.dims, dtype=np.float32)
        for token in text.lower().split():
            token_hash = int(hashlib.sha256(token.encode("utf-8")).hexdigest(), 16)
            vector[token_hash % self.dims] += 1.0
        norm = np.linalg.norm(vector)
        return vector if norm == 0 else vector / norm

    def embed_documents(self, texts: list[str]) -> np.ndarray:
        return np.vstack([self._embed(text) for text in texts]) if texts else np.empty((0, self.dims), dtype=np.float32)

    def embed_query(self, text: str) -> np.ndarray:
        return self._embed(text)


class SentenceTransformerEmbeddingsClient:
    def __init__(self, model_name: str) -> None:
        from sentence_transformers import SentenceTransformer

        self.model = SentenceTransformer(model_name)

    def embed_documents(self, texts: list[str]) -> np.ndarray:
        if not texts:
            return np.empty((0, 384), dtype=np.float32)
        return np.asarray(self.model.encode(texts, normalize_embeddings=True), dtype=np.float32)

    def embed_query(self, text: str) -> np.ndarray:
        return np.asarray(self.model.encode([text], normalize_embeddings=True)[0], dtype=np.float32)


def build_embeddings_client(model_name: str) -> EmbeddingsClient:
    try:
        return SentenceTransformerEmbeddingsClient(model_name)
    except Exception as exc:  # pragma: no cover
        logger.warning("Falling back to hashing embeddings because sentence-transformers could not load: %s", exc)
        return HashingEmbeddingsClient()

