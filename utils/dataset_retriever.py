"""
dataset_retriever.py

Retrieve relevant research papers
from the Kaggle dataset FAISS index.
"""

from utils.embeddings import EmbeddingGenerator
from utils.dataset_vector_store import DatasetVectorStore


class DatasetRetriever:
    """
    Search the Kaggle dataset.
    """

    def __init__(self):

        self.embedder = EmbeddingGenerator()

        self.store = DatasetVectorStore()

        self.store.load_index()

    def retrieve(
        self,
        query,
        top_k=5,
        minimum_similarity=0
    ):
        """
        Retrieve research papers.
        """

        query_embedding = self.embedder.generate_query_embedding(
            query
        )

        results = self.store.search(
            query_embedding=query_embedding,
            top_k=top_k,
            minimum_similarity=minimum_similarity
        )

        return results