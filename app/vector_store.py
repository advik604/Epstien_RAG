import faiss
import numpy as np
import pickle
import os

class VectorStore:
    def __init__(self, dim):
        self.index = faiss.IndexFlatL2(dim)
        self.texts = []
        self.metadata = []

    def add(self, embeddings, texts, metadata):
        self.index.add(np.array(embeddings).astype("float32"))
        self.texts.extend(texts)
        self.metadata.extend(metadata)

    def save(self, path):
        faiss.write_index(self.index, f"{path}/index.faiss")
        with open(f"{path}/metadata.pkl", "wb") as f:
            pickle.dump((self.texts, self.metadata), f)

    def load(self, path):
        self.index = faiss.read_index(f"{path}/index.faiss")
        with open(f"{path}/metadata.pkl", "rb") as f:
            self.texts, self.metadata = pickle.load(f)

    def search(self, query_embedding, top_k):
        D, I = self.index.search(
            np.array([query_embedding]).astype("float32"),
            top_k
        )
        results = []
        for idx in I[0]:
            results.append({
                "content": self.texts[idx],
                "metadata": self.metadata[idx]
            })
        return results
