from sentence_transformers import SentenceTransformer

class EmbeddingModel:
    
    def __init__(self):
        # load pretrained embedding model
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def encode(self, texts):
        """
        Convert text to vector embeddings
        """
        return self.model.encode(texts)