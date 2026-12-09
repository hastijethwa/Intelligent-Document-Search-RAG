import os

from utils.pdf_loader import DocumentLoader
from utils.chunking import TextChunker
from utils.embeddings import EmbeddingGenerator
from utils.vector_store import VectorStore


def rebuild_index():

    upload_folder = "data/uploaded_documents"

    # Delete old index files
    if os.path.exists("vector_db/faiss_index.index"):
        os.remove("vector_db/faiss_index.index")

    if os.path.exists("vector_db/metadata.pkl"):
        os.remove("vector_db/metadata.pkl")

    all_chunks = []

    if not os.path.exists(upload_folder):
        return

    for file in os.listdir(upload_folder):

        if not file.endswith(".pdf"):
            continue

        file_path = os.path.join(upload_folder, file)

        pages = DocumentLoader.load_pdf(file_path)

        chunker = TextChunker()
        chunks = chunker.create_chunks(pages)

        generator = EmbeddingGenerator()
        embedded_chunks = generator.generate_embeddings(chunks)

        all_chunks.extend(embedded_chunks)

    if len(all_chunks) == 0:
        return

    store = VectorStore()

    store.create_index(all_chunks)

    store.save_index()