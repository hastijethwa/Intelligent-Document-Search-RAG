"""
retriever.py

Retrieves the most relevant document chunks
using Uploaded PDFs and the Research Dataset.
"""

import os

from config import FAISS_INDEX_FILE

from utils.embeddings import EmbeddingGenerator
from utils.vector_store import VectorStore
from utils.dataset_retriever import DatasetRetriever


class Retriever:
    """
    Retrieve relevant results from uploaded PDFs
    and the Research Dataset.
    """

    def __init__(self):

        # ----------------------------------
        # Embedding Generator
        # ----------------------------------

        self.embedding_generator = EmbeddingGenerator()

        # ----------------------------------
        # PDF Vector Store
        # ----------------------------------

        self.vector_store = VectorStore()

        self.pdf_index_loaded = False

        if os.path.exists(FAISS_INDEX_FILE):

            self.vector_store.load_index()

            self.pdf_index_loaded = (
                self.vector_store.index_loaded
            )

        # ----------------------------------
        # Research Dataset
        # ----------------------------------

        self.dataset_retriever = DatasetRetriever()

    # ----------------------------------
    # Retrieve
    # ----------------------------------

    def retrieve(
        self,
        query,
        top_k=8,
        selected_file="All Documents",
        minimum_similarity=0,
        page_number=None
    ):
        """
        Retrieve relevant results from PDFs
        and research dataset.
        """

        # ----------------------------------
        # Generate Query Embedding
        # ----------------------------------

        query_embedding = (
            self.embedding_generator
            .generate_query_embedding(query)
        )

        pdf_results = []

        # ==================================
        # Uploaded PDF Search
        # ==================================

        if self.pdf_index_loaded:

            raw_pdf_results = (
                self.vector_store.search(
                    query_embedding=query_embedding,
                    top_k=top_k,
                    selected_file=selected_file,
                    minimum_similarity=minimum_similarity,
                    page_number=page_number
                )
            )

            # ----------------------------------
            # Remove Duplicate Pages
            # ----------------------------------

            seen_pages = set()

            for result in raw_pdf_results:

                page_key = (
                    result["file_name"],
                    result["page"]
                )

                if page_key in seen_pages:

                    continue

                result["source"] = "Uploaded PDF"

                pdf_results.append(result)

                seen_pages.add(page_key)

        # ==================================
        # Research Dataset Search
        # ==================================

        dataset_results = (
            self.dataset_retriever.retrieve(
                query=query,
                top_k=top_k,
                minimum_similarity=minimum_similarity
            )
        )

        for result in dataset_results:

            result["source"] = "Research Dataset"

        # ==================================
        # Merge Results
        # ==================================

        all_results = (
            pdf_results +
            dataset_results
        )

        # ----------------------------------
        # Sort by Similarity
        # ----------------------------------

        all_results.sort(
            key=lambda x: x["similarity"],
            reverse=True
        )

        # ----------------------------------
        # Final Top-K Results
        # ----------------------------------

        return all_results[:top_k]