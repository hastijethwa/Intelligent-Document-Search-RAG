import sys
from pathlib import Path

# Add the project root to Python's import path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from pathlib import Path

from utils.pdf_loader import DocumentLoader
from utils.chunking import TextChunker

pdf_path = Path("data/uploaded_documents/notes.pdf")

pages = DocumentLoader.load_pdf(pdf_path)

chunker = TextChunker()

chunks = chunker.create_chunks(pages)

print(f"\nTotal Chunks: {len(chunks)}\n")

for chunk in chunks:
    print("=" * 60)
    print(f"File : {chunk['file_name']}")
    print(f"Page : {chunk['page']}")
    print(chunk["text"])
    print("=" * 60)