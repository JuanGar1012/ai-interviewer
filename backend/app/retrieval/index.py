from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np


@dataclass
class RetrievalHit:
    item_id: int
    score: float
    metadata: dict[str, Any]


class NumpyVectorIndex:
    def __init__(self) -> None:
        self.embeddings = np.empty((0, 0), dtype=np.float32)
        self.ids: list[int] = []
        self.metadata: list[dict[str, Any]] = []

    def build(self, embeddings: np.ndarray, ids: list[int], metadata: list[dict[str, Any]]) -> None:
        self.embeddings = embeddings
        self.ids = ids
        self.metadata = metadata

    def search(self, query_embedding: np.ndarray, top_k: int) -> list[RetrievalHit]:
        if self.embeddings.size == 0:
            return []
        scores = self.embeddings @ query_embedding
        top_indices = np.argsort(scores)[::-1][:top_k]
        return [
            RetrievalHit(
                item_id=self.ids[index],
                score=float(scores[index]),
                metadata=self.metadata[index],
            )
            for index in top_indices
        ]

