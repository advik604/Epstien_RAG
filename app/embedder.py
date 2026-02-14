from sentence_transformers import SentenceTransformer
from app.config import EMBED_MODEL

class Embedder:
    def __init__(self):
        # Load the model
        self.model = SentenceTransformer(EMBED_MODEL)

    def embed(self, texts):
        # Fast mode: smaller batch, CPU
        return self.model.encode(
            texts,
            show_progress_bar=True,
            batch_size=8,      # smaller batches → lower RAM usage
            device="cpu"       # force CPU
        )
