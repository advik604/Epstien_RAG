from app.embedder import Embedder
from app.vector_store import VectorStore
from app.groq_client import GroqClient
from app.retriever import retrieve
import os

embedder = Embedder()
vector_store = VectorStore(dim=1024)
vector_store.load("index/faiss_index")
groq_client = GroqClient()

def ask_question(question):
    retrieved_docs = retrieve(question, embedder, vector_store)

    context = "\n\n".join([doc["content"] for doc in retrieved_docs])

    answer = groq_client.generate(context, question)

    return {
        "answer": answer,
        "sources": [doc["metadata"] for doc in retrieved_docs]
    }
