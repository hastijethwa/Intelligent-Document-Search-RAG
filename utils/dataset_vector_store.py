"""
dataset_vector_store.py

Handles FAISS indexing and searching
for the Kaggle research paper dataset.
"""

import os
import faiss
import pickle
import numpy as np

from config import EMBEDDING_DIMENSION


class DatasetVectorStore:
    """
    Handles creation, storage and searching
    of the research paper dataset embeddings.
    """

    def __init__(self):

        # ----------------------------------
        # Cosine Similarity Index
        # ----------------------------------

        self.index = faiss.IndexFlatIP(
            EMBEDDING_DIMENSION
        )

        self.metadata = []

        self.index_path = (
            "data/dataset_index/dataset.faiss"
        )

        self.metadata_path = (
            "data/dataset_index/dataset_metadata.pkl"
        )

    # ----------------------------------
    # Create Index
    # ----------------------------------

    def create_index(
        self,
        embedded_documents
    ):
        """
        Create dataset FAISS index.
        """

        embeddings = np.array(
            [
                document["embedding"]
                for document in embedded_documents
            ],
            dtype="float32"
        )

        # ----------------------------------
        # Normalize embeddings
        # ----------------------------------

        faiss.normalize_L2(
            embeddings
        )

        self.index.add(
            embeddings
        )

        for document in embedded_documents:

            self.metadata.append({

                "title": document["title"],

                "authors": document["authors"],

                "category": document["category"],

                "text": document["text"]

            })

        print(
            f"✅ Total Dataset Papers Indexed : "
            f"{len(self.metadata)}"
        )

    # ----------------------------------
    # Save Index
    # ----------------------------------

    def save_index(self):

        os.makedirs(
            os.path.dirname(
                self.index_path
            ),
            exist_ok=True
        )

        faiss.write_index(
            self.index,
            self.index_path
        )

        with open(
            self.metadata_path,
            "wb"
        ) as file:

            pickle.dump(
                self.metadata,
                file
            )

        print(
            "✅ Dataset FAISS Index Saved"
        )

    # ----------------------------------
    # Load Index
    # ----------------------------------

    def load_index(self):
        """
        Load dataset FAISS index.
        """

        if (
            not os.path.exists(
                self.index_path
            )
            or
            not os.path.exists(
                self.metadata_path
            )
        ):

            print(
                "⚠ Research Dataset index not found."
            )

            return

        self.index = faiss.read_index(
            self.index_path
        )

        with open(
            self.metadata_path,
            "rb"
        ) as file:

            self.metadata = pickle.load(
                file
            )

        print(
            "✅ Dataset FAISS Index Loaded"
        )

    # ----------------------------------
    # Search
    # ----------------------------------

    def search(
        self,
        query_embedding,
        top_k=5,
        minimum_similarity=0
    ):
        """
        Search dataset using cosine similarity.
        """

        if self.index.ntotal == 0:

            return []

        query_vector = np.array(
            [query_embedding],
            dtype="float32"
        )

        # ----------------------------------
        # Normalize query
        # ----------------------------------

        faiss.normalize_L2(
            query_vector
        )

        similarities, indices = self.index.search(
            query_vector,
            max(
                top_k * 5,
                20
            )
        )

        results = []

        for similarity, index in zip(
            similarities[0],
            indices[0]
        ):

            if index == -1:

                continue

            result = self.metadata[index].copy()

            # ----------------------------------
            # Cosine Similarity
            # ----------------------------------

            similarity_percentage = (
                float(similarity) * 100
            )

            similarity_percentage = max(
                0,
                min(
                    100,
                    similarity_percentage
                )
            )

            result["similarity"] = round(
                similarity_percentage,
                2
            )

            # ----------------------------------
            # Similarity Filter
            # ----------------------------------

            if (
                result["similarity"]
                <
                minimum_similarity
            ):

                continue

            results.append(
                result
            )

            if len(results) >= top_k:

                break

        return results