"""
embeddings.py

Generate normalized embeddings for document chunks
and user queries using Sentence Transformers.
"""

from typing import Dict, List

import numpy as np
from sentence_transformers import SentenceTransformer

from config import EMBEDDING_MODEL


class EmbeddingGenerator:
    """
    Generate normalized embeddings for document chunks
    and user queries.
    """

    def __init__(self):
        """
        Load the embedding model.
        """

        self.model = SentenceTransformer(
            EMBEDDING_MODEL
        )

    def generate_embeddings(
        self,
        chunks: List[Dict]
    ) -> List[Dict]:
        """
        Generate normalized embeddings for document chunks.
        """

        embedded_chunks = []

        for chunk in chunks:

            embedding = self.model.encode(
                chunk["text"],
                convert_to_numpy=True,
                normalize_embeddings=True
            )

            embedding = np.asarray(
                embedding,
                dtype="float32"
            )

            embedded_chunks.append({

                "file_name": chunk["file_name"],

                "page": chunk["page"],

                "text": chunk["text"],

                "embedding": embedding

            })

        return embedded_chunks

    def generate_query_embedding(
        self,
        query: str
    ):
        """
        Generate a normalized embedding for a user query.
        """

        embedding = self.model.encode(
            query,
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        return np.asarray(
            embedding,
            dtype="float32"
        )