import os
import sys
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from src.utils import get_vector_store

PDF_PATH = os.path.join(os.path.dirname(__file__), "..", "document.pdf")


def ingest():
    if not os.path.exists(PDF_PATH):
        print(f"ERROR: document.pdf not found at {PDF_PATH}")
        sys.exit(1)

    print("Loading PDF...")
    loader = PyPDFLoader(PDF_PATH)
    documents = loader.load()
    print(f"Loaded {len(documents)} pages.")

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    chunks = splitter.split_documents(documents)
    print(f"Split into {len(chunks)} chunks.")

    print("Connecting to vector store and ingesting chunks...")
    store = get_vector_store()
    store.add_documents(chunks)
    print("Ingestion complete.")


if __name__ == "__main__":
    ingest()
