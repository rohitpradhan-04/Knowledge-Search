# utils/pdf_processor.py
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import re


def _normalize_text(text: str) -> str:
    """Collapse excessive whitespace and strip control characters."""
    cleaned = re.sub(r"\s+", " ", text)
    return cleaned.strip()


def process_pdf(pdf_path):
    # Load PDF
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    for doc in documents:
        doc.page_content = _normalize_text(doc.page_content)

    # Split into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )

    chunks = text_splitter.split_documents(documents)
    print(f"Created {len(chunks)} chunks from PDF")
    return chunks