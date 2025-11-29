# Embedding model for medical text using sentence-transformers

import numpy as np
from sentence_transformers import SentenceTransformer
import torch


class MedicalEmbeddingModel:
    def __init__(self, model_name="sentence-transformers/all-MiniLM-L6-v2"):
        print(f"Loading embedding model: {model_name}")
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model = SentenceTransformer(model_name, device=self.device)
        self.embedding_dim = self.model.get_sentence_embedding_dimension()
        print(f"Model loaded. Embedding dim: {self.embedding_dim}")

    def encode(self, texts, show_progress=False):
        if isinstance(texts, str):
            texts = [texts]

        embeddings = self.model.encode(
            texts,
            show_progress_bar=show_progress,
            convert_to_numpy=True,
            normalize_embeddings=True
        )
        return embeddings

    def similarity(self, text1, text2):
        emb1 = self.encode(text1)
        emb2 = self.encode(text2)
        return float(np.dot(emb1[0], emb2[0]))

    def batch_similarity(self, query, candidates):
        query_emb = self.encode(query)
        candidate_embs = self.encode(candidates)
        similarities = np.dot(candidate_embs, query_emb[0])
        return similarities.tolist()


if __name__ == "__main__":
    print("\nTesting embedding model...")
    model = MedicalEmbeddingModel()

    test_symptoms = [
        "I have a severe headache and fever",
        "My head hurts and I feel hot",
        "I have chest pain and shortness of breath",
    ]

    query = test_symptoms[0]
    print(f"\nQuery: '{query}'")

    for candidate in test_symptoms[1:]:
        sim = model.similarity(query, candidate)
        print(f"  vs '{candidate}' -> {sim:.4f}")
