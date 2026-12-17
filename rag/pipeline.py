from rag.pdf_loader import extract_pages
from rag.chunker import chunk_text
from rag.vector_store import create_vector_store, search_chunks


def process_pdf(pdf_path):
    pages = extract_pages(pdf_path)
    chunks = chunk_text(pages)

    if not chunks:
        raise ValueError("No text found. This PDF may contain only scanned images.")

    index = create_vector_store(chunks)

    return chunks, index


def retrieve_context(question, chunks, index):
    return search_chunks(question, chunks, index)
