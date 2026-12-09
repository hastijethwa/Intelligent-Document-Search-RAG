"""
dataset_indexer.py

Creates FAISS index for the
Kaggle arXiv dataset.
"""

import sys

print("Python executable:", sys.executable)
print("Python version:", sys.version)

from utils.dataset_loader import DatasetLoader
from utils.embeddings import EmbeddingGenerator
from utils.dataset_vector_store import DatasetVectorStore


class DatasetIndexer:
    """
    Builds the dataset FAISS index.
    """

    def build_index(
        self,
        limit=5000
    ):

        print("Loading Dataset...")

        loader = DatasetLoader()

        documents = loader.load_dataset(
            limit=limit
        )

        print(
            f"Loaded {len(documents)} papers."
        )

        print(
            "Generating Embeddings..."
        )

        generator = EmbeddingGenerator()

        embedded_documents = []

        for document in documents:

            # ----------------------------------
            # Generate normalized embedding
            # ----------------------------------

            embedding = generator.model.encode(
                document["text"],
                convert_to_numpy=True,
                normalize_embeddings=True
            )

            embedded_documents.append({

                "title": document["title"],

                "authors": document["authors"],

                "category": document["category"],

                "text": document["text"],

                "embedding": embedding

            })

        print(
            "Creating FAISS Index..."
        )

        store = DatasetVectorStore()

        store.create_index(
            embedded_documents
        )

        store.save_index()

        print(
            "✅ Dataset indexing completed successfully."
        )


if __name__ == "__main__":

    DatasetIndexer().build_index(
        limit=5000
    )