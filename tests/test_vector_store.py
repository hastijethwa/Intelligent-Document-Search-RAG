import sys
from pathlib import Path

# Add project root
sys.path.append(str(Path(__file__).resolve().parent.parent))

from utils.pdf_loader import DocumentLoader
from utils.chunking import TextChunker
from utils.embeddings import EmbeddingGenerator
from utils.vector_store import VectorStore

pdf_path = Path("data/uploaded_documents/notes.pdf")

# -----------------------------
# Load PDF
# -----------------------------
pages = DocumentLoader.load_pdf(pdf_path)

# -----------------------------
# Create Chunks
# -----------------------------
chunker = TextChunker()
chunks = chunker.create_chunks(pages)

# -----------------------------
# Generate Embeddings
# -----------------------------
generator = EmbeddingGenerator()
embedded_chunks = generator.generate_embeddings(chunks)

# -----------------------------
# Create FAISS Index
# -----------------------------
store = VectorStore()
store.create_index(embedded_chunks)

# -----------------------------
# Save Index
# -----------------------------
store.save_index()

print("=" * 60)
print("FAISS Index Created Successfully")
print("=" * 60)
print(f"Total Indexed Chunks : {len(store.metadata)}")

# -----------------------------
# Load Index
# -----------------------------
print("\nLoading saved index...\n")

store.load_index()

print(f"Loaded Chunks : {len(store.metadata)}")

# -----------------------------
# Search Test
# -----------------------------
query_embedding = embedded_chunks[0]["embedding"]

results = store.search(
    query_embedding=query_embedding,
    top_k=3
)

print("\nSearch Results\n")

for i, result in enumerate(results, start=1):

    print("=" * 60)
    print(f"Result #{i}")
    print("-" * 60)

    print(f"File Name  : {result['file_name']}")
    print(f"Page       : {result['page']}")
    print(f"Similarity : {result['similarity']} %")

    print("\nText:")
    print(result["text"][:200])

    print("=" * 60)