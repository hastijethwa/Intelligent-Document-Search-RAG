from langchain_text_splitters import RecursiveCharacterTextSplitter
from config import CHUNK_SIZE, CHUNK_OVERLAP


class TextChunker:
    """
    Splits extracted document text into smaller chunks
    for embedding and semantic search.
    """

    def __init__(self):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP
        )

    def create_chunks(self, pages):
        """
        Create text chunks from extracted pages.

        Args:
            pages (list): List of page dictionaries.

        Returns:
            list: List of chunk dictionaries.
        """

        chunks = []

        for page in pages:

            split_text = self.splitter.split_text(page["text"])

            for chunk in split_text:

                chunks.append({
                    "file_name": page["file_name"],
                    "page": page["page"],
                    "text": chunk
                })

        return chunks