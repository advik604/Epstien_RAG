from app.config import TOP_K

def retrieve(query, embedder, vector_store):
    query_embedding = embedder.embed([query])[0]
    return vector_store.search(query_embedding, TOP_K)
