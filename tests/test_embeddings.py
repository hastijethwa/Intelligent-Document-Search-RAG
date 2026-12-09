import sys
from pathlib import Path

# Add project root to Python path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from utils.pdf_loader import DocumentLoader
from utils.chunking import TextChunker
from utils.embeddings import EmbeddingGenerator

pdf_path = Path("data/uploaded_documents/notes.pdf")

pages = DocumentLoader.load_pdf(pdf_path)

chunker = TextChunker()

chunks = chunker.create_chunks(pages)

generator = EmbeddingGenerator()

embedded_chunks = generator.generate_embeddings(chunks)

print("=" * 60)
print("Embedding Generation Successful")
print("=" * 60)

print("Total Chunks :", len(embedded_chunks))

print()

print("First Chunk Information")
print("-" * 60)

print(f"File Name : {embedded_chunks[0]['file_name']}")
print(f"Page      : {embedded_chunks[0]['page']}")

print()

print("Chunk Text:")
print(embedded_chunks[0]["text"])

print()

print(f"Embedding Dimension : {len(embedded_chunks[0]['embedding'])}")

print()

print("First 10 Embedding Values:")
print(embedded_chunks[0]["embedding"][:10])