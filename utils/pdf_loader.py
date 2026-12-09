from pathlib import Path
from pypdf import PdfReader
from docx import Document


class DocumentLoader:
    """
    Handles loading and text extraction from documents.
    """

    @staticmethod
    def load_pdf(file_path):

        pages = []

        reader = PdfReader(file_path)

        file_name = Path(file_path).name

        for page_number, page in enumerate(reader.pages, start=1):

            text = page.extract_text()

            if text:

                pages.append({
                    "file_name": file_name,
                    "page": page_number,
                    "text": text.strip()
                })

        return pages

    @staticmethod
    def load_docx(file_path):

        document = Document(file_path)

        file_name = Path(file_path).name

        full_text = []

        for paragraph in document.paragraphs:

            if paragraph.text.strip():

                full_text.append(paragraph.text)

        return [{
            "file_name": file_name,
            "page": 1,
            "text": "\n".join(full_text)
        }]