from pathlib import Path

# Project Root
BASE_DIR = Path(__file__).resolve().parent

# Data folders
UPLOAD_DIR = BASE_DIR / "data" / "uploaded_documents"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
VECTOR_DB_DIR = BASE_DIR / "vector_db"

# Embedding model
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Embedding Dimension
EMBEDDING_DIMENSION = 384

# LLM model
LLM_MODEL = "llama3"

# Chunk settings
CHUNK_SIZE = 800
CHUNK_OVERLAP = 250

# Retrieval
TOP_K = 5

FAISS_INDEX_FILE = "vector_db/faiss_index.index"
METADATA_FILE = "vector_db/metadata.pkl"