from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.config import CHUNK_SIZE, CHUNK_OVERLAP

def chunk_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    chunks = []

    for doc in documents:
        split_text = splitter.split_text(doc["content"])

        for chunk in split_text:
            chunks.append({
                "content": chunk,
                "source": doc["filename"]
            })

    return chunks
