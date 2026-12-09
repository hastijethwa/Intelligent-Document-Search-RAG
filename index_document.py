"""
index_documents.py

Indexes all PDF and DOCX documents present in the
uploaded_documents folder.
"""

from pathlib import Path

from utils.pdf_loader import DocumentLoader
from utils.chunking import TextChunker
from utils.embeddings import EmbeddingGenerator
from utils.vector_store import VectorStore

DOCUMENTS_FOLDER = Path("data/uploaded_documents")


def index_documents():
    """
    Index all PDF and DOCX documents and return indexing statistics.
    """

    all_pages = []

    pdf_files = list(DOCUMENTS_FOLDER.glob("*.pdf"))
    docx_files = list(DOCUMENTS_FOLDER.glob("*.docx"))

    files = pdf_files + docx_files

    if not files:
        return {
            "success": False,
            "message": "No PDF or DOCX files found."
        }

    for file in files:

        if file.suffix.lower() == ".pdf":
            pages = DocumentLoader.load_pdf(file)
        else:
            pages = DocumentLoader.load_docx(file)

        all_pages.extend(pages)

    chunker = TextChunker()
    chunks = chunker.create_chunks(all_pages)

    generator = EmbeddingGenerator()
    embedded_chunks = generator.generate_embeddings(chunks)

    store = VectorStore()
    store.create_index(embedded_chunks)
    store.save_index()

    return {
        "success": True,
        "documents": len(files),
        "pages": len(all_pages),
        "chunks": len(chunks)
    }


def main():

    result = index_documents()

    if result["success"]:

        print("=" * 60)
        print("Document Indexing Completed Successfully")
        print("=" * 60)
        print(f"Documents : {result['documents']}")
        print(f"Pages      : {result['pages']}")
        print(f"Chunks     : {result['chunks']}")

    else:
        print(result["message"])


if __name__ == "__main__":
    main()