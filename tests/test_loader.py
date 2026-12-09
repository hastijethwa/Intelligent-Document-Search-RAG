import sys
from pathlib import Path

# Add project root to Python path
sys.path.append(str(Path(__file__).resolve().parent.parent))

from utils.pdf_loader import DocumentLoader

pdf_path = Path("data/uploaded_documents/notes.pdf")

print("Exists:", pdf_path.exists())
print("Size:", pdf_path.stat().st_size)

pages = DocumentLoader.load_pdf(pdf_path)

for page in pages:
    print("=" * 60)
    print(f"File : {page['file_name']}")
    print(f"Page : {page['page']}")
    print("=" * 60)
    print(page["text"])