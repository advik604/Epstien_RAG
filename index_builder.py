import os
from app.pdf_loader import load_all_pdfs
from app.chunker import chunk_documents
from app.embedder import Embedder
from app.vector_store import VectorStore

PDF_PATH = "data"
INDEX_PATH = "index/faiss_index"

def main():
    print("Loading PDFs...")
    docs = load_all_pdfs(PDF_PATH)
    if not docs:
        print("❌ No PDFs found")
        return

    print("Chunking documents...")
    chunks = chunk_documents(docs)

    print(f"Using {len(chunks)} chunks for fast mode")

    print("Loading fast embedding model...")
    embedder = Embedder()

    texts = [c["content"] for c in chunks]
    metadata = [c["source"] for c in chunks]

    print("Creating embeddings...")
    embeddings = embedder.embed(texts)

    print("Creating FAISS index...")
    vector_store = VectorStore(dim=len(embeddings[0]))
    vector_store.add(embeddings, texts, metadata)

    os.makedirs(INDEX_PATH, exist_ok=True)
    vector_store.save(INDEX_PATH)

    print("✅ Fast FAISS index created successfully!")

if __name__ == "__main__":
    main()
