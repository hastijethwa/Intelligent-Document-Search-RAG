"""
search_engine.py

Provides a high-level interface for semantic document search.
"""

from utils.retriever import Retriever


class SearchEngine:
    """
    High-level search engine that communicates with the Retriever.
    """

    def __init__(self):
        """
        Initialize the Search Engine.
        """

        self.retriever = Retriever()

        print("✅ Search Engine initialized successfully.")
        
    def search(self, query: str, top_k: int = 5):
        """
        Search the document for the most relevant chunks.

        Args:
            query (str): User search query.
            top_k (int): Number of results to return.

        Returns:
            list: Retrieved document chunks.
        """

        if not query.strip():
            raise ValueError("Search query cannot be empty.")

        results = self.retriever.retrieve(
            query=query,
            top_k=top_k
        )

        return results