"""
Medical Symptom Embedding Model

Uses sentence-transformers (BioBERT-based) to create semantic embeddings
of medical symptoms for similarity search.

This demonstrates:
- Transfer learning (using pre-trained medical models)
- Embedding generation (NLP concept)
- Semantic similarity (vector space models)
"""

import os
import numpy as np
from sentence_transformers import SentenceTransformer
from typing import List, Union
import torch


class MedicalEmbeddingModel:
    """
    Wrapper for medical text embedding using sentence-transformers.

    Uses models fine-tuned on biomedical text for better medical domain understanding.
    """

    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        """
        Initialize the embedding model.

        Args:
            model_name: HuggingFace model name. Options:
                - "sentence-transformers/all-MiniLM-L6-v2" (fast, general)
                - "pritamdeka/S-PubMedBert-MS-MARCO" (medical-specific)
                - "microsoft/BiomedNLP-PubMedBERT-base-uncased-abstract" (biomedical)
        """
        print(f"Loading embedding model: {model_name}")

        # Check for GPU availability
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"Using device: {self.device}")

        # Load model
        self.model = SentenceTransformer(model_name, device=self.device)
        self.embedding_dim = self.model.get_sentence_embedding_dimension()

        print(f"✓ Model loaded. Embedding dimension: {self.embedding_dim}")

    def encode(self, texts: Union[str, List[str]], show_progress: bool = False) -> np.ndarray:
        """
        Generate embeddings for text(s).

        Args:
            texts: Single string or list of strings to embed
            show_progress: Show progress bar for batch encoding

        Returns:
            numpy array of shape (n_texts, embedding_dim)
        """
        if isinstance(texts, str):
            texts = [texts]

        embeddings = self.model.encode(
            texts,
            show_progress_bar=show_progress,
            convert_to_numpy=True,
            normalize_embeddings=True  # L2 normalization for cosine similarity
        )

        return embeddings

    def similarity(self, text1: str, text2: str) -> float:
        """
        Compute cosine similarity between two texts.

        Args:
            text1: First text
            text2: Second text

        Returns:
            Similarity score between 0 and 1
        """
        emb1 = self.encode(text1)
        emb2 = self.encode(text2)

        # Cosine similarity (embeddings are already normalized)
        similarity = np.dot(emb1[0], emb2[0])

        return float(similarity)

    def batch_similarity(self, query: str, candidates: List[str]) -> List[float]:
        """
        Compute similarity between a query and multiple candidates.

        Args:
            query: Query text
            candidates: List of candidate texts

        Returns:
            List of similarity scores
        """
        query_emb = self.encode(query)
        candidate_embs = self.encode(candidates)

        # Batch cosine similarity
        similarities = np.dot(candidate_embs, query_emb[0])

        return similarities.tolist()


def test_embedding_model():
    """
    Test the embedding model with medical examples.
    """
    print("\n=== Testing Medical Embedding Model ===\n")

    model = MedicalEmbeddingModel()

    # Test cases
    test_symptoms = [
        "I have a severe headache and fever",
        "My head hurts and I feel hot",
        "I have chest pain and shortness of breath",
        "I have a cough and runny nose",
    ]

    print("Computing similarities:\n")

    query = test_symptoms[0]
    print(f"Query: '{query}'\n")

    for candidate in test_symptoms[1:]:
        sim = model.similarity(query, candidate)
        print(f"  vs '{candidate}'")
        print(f"  Similarity: {sim:.4f}\n")

    # Batch similarity
    print("\nBatch similarity scores:")
    scores = model.batch_similarity(query, test_symptoms[1:])
    for candidate, score in zip(test_symptoms[1:], scores):
        print(f"  {score:.4f} - {candidate}")


if __name__ == "__main__":
    test_embedding_model()
