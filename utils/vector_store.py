"""
vector_store.py

Handles creation, storage and searching
of document embeddings using FAISS.
"""

import os
import faiss
import pickle
import numpy as np
from typing import List, Dict

from config import (
    EMBEDDING_DIMENSION,
    FAISS_INDEX_FILE,
    METADATA_FILE
)


class VectorStore:
    """
    Handles creation, storage and searching
    of document embeddings using FAISS.
    """

    def __init__(self):

        # ----------------------------------
        # Cosine Similarity Index
        # ----------------------------------

        self.index = faiss.IndexFlatIP(
            EMBEDDING_DIMENSION
        )

        self.metadata = []

        self.index_loaded = False

    # ----------------------------------
    # Create Index
    # ----------------------------------

    def create_index(
        self,
        embedded_chunks: List[Dict]
    ):
        """
        Create or update FAISS index.
        """

        # If an old index exists, load it
        if os.path.exists(FAISS_INDEX_FILE):

            self.load_index()

        embeddings = np.array(
            [
                chunk["embedding"]
                for chunk in embedded_chunks
            ],
            dtype="float32"
        )

        # ----------------------------------
        # Ensure normalized embeddings
        # ----------------------------------

        faiss.normalize_L2(
            embeddings
        )

        self.index.add(
            embeddings
        )

        for chunk in embedded_chunks:

            self.metadata.append({

                "file_name": chunk["file_name"],

                "page": chunk["page"],

                "text": chunk["text"]

            })

        self.index_loaded = True

        print(
            f"✅ Total Indexed Chunks : "
            f"{len(self.metadata)}"
        )

    # ----------------------------------
    # Save Index
    # ----------------------------------

    def save_index(self):

        os.makedirs(
            os.path.dirname(
                str(FAISS_INDEX_FILE)
            ),
            exist_ok=True
        )

        faiss.write_index(
            self.index,
            str(FAISS_INDEX_FILE)
        )

        with open(
            METADATA_FILE,
            "wb"
        ) as file:

            pickle.dump(
                self.metadata,
                file
            )

        print(
            "✅ FAISS PDF Index Saved"
        )

    # ----------------------------------
    # Load Index
    # ----------------------------------

    def load_index(self):

        if (
            not os.path.exists(
                FAISS_INDEX_FILE
            )
            or
            not os.path.exists(
                METADATA_FILE
            )
        ):

            print(
                "⚠ No uploaded PDF index found."
            )

            self.index_loaded = False

            return

        self.index = faiss.read_index(
            str(FAISS_INDEX_FILE)
        )

        with open(
            METADATA_FILE,
            "rb"
        ) as file:

            self.metadata = pickle.load(
                file
            )

        self.index_loaded = True

        print(
            "✅ FAISS PDF Index Loaded"
        )

    # ----------------------------------
    # Search
    # ----------------------------------

    def search(
        self,
        query_embedding,
        top_k=5,
        selected_file="All Documents",
        minimum_similarity=0,
        page_number=None
    ):
        """
        Search FAISS index using cosine similarity.
        """

        if not self.index_loaded:

            return []

        query_vector = np.array(
            [query_embedding],
            dtype="float32"
        )

        # ----------------------------------
        # Normalize query embedding
        # ----------------------------------

        faiss.normalize_L2(
            query_vector
        )

        distances, indices = self.index.search(
            query_vector,
            max(
                top_k * 5,
                20
            )
        )

        results = []

        for similarity, index in zip(
            distances[0],
            indices[0]
        ):

            if index == -1:

                continue

            result = self.metadata[index].copy()

            # ----------------------------------
            # File Filter
            # ----------------------------------

            if (
                selected_file != "All Documents"
                and
                result["file_name"] != selected_file
            ):

                continue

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

            # ----------------------------------
            # Page Filter
            # ----------------------------------

            if (
                page_number is not None
                and
                result["page"] != page_number
            ):

                continue

            results.append(
                result
            )

            if len(results) >= top_k:

                break

        return results