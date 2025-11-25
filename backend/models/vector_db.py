"""
Vector Database for Medical Case Retrieval

Uses FAISS (Facebook AI Similarity Search) for efficient nearest neighbor search.

This demonstrates:
- Vector similarity search
- Nearest neighbors algorithm
- RAG (Retrieval-Augmented Generation) foundation
"""

import os
import pickle
import numpy as np
import faiss
from typing import List, Dict, Tuple
from models.embedding_model import MedicalEmbeddingModel
from data.generate_synthetic_data import load_synthetic_data


class MedicalVectorDB:
    """
    Vector database for storing and retrieving medical cases using FAISS.
    """

    def __init__(self, embedding_model: MedicalEmbeddingModel = None):
        """
        Initialize the vector database.

        Args:
            embedding_model: Pre-initialized embedding model (or creates new one)
        """
        self.embedding_model = embedding_model or MedicalEmbeddingModel()
        self.index = None
        self.cases = []
        self.embedding_dim = self.embedding_model.embedding_dim

    def build_index(self, cases: List[Dict], save_path: str = None):
        """
        Build FAISS index from clinical cases.

        Args:
            cases: List of clinical case dictionaries
            save_path: Optional path to save the index
        """
        print(f"\nBuilding vector index from {len(cases)} cases...")

        self.cases = cases

        # Extract symptom texts for embedding
        symptom_texts = [case['symptoms'] for case in cases]

        # Generate embeddings
        print("Generating embeddings...")
        embeddings = self.embedding_model.encode(symptom_texts, show_progress=True)

        # Create FAISS index
        # Using IndexFlatIP for cosine similarity (Inner Product with normalized vectors)
        print("Creating FAISS index...")
        self.index = faiss.IndexFlatIP(self.embedding_dim)

        # Add embeddings to index
        self.index.add(embeddings.astype('float32'))

        print(f"✓ Index built with {self.index.ntotal} vectors")

        # Save if path provided
        if save_path:
            self.save(save_path)

    def search(self, query: str, k: int = 5) -> List[Tuple[Dict, float]]:
        """
        Search for similar cases using symptom query.

        Args:
            query: Symptom description query
            k: Number of nearest neighbors to return

        Returns:
            List of (case, similarity_score) tuples
        """
        if self.index is None:
            raise ValueError("Index not built. Call build_index() first.")

        # Embed the query
        query_embedding = self.embedding_model.encode(query)

        # Search FAISS index
        scores, indices = self.index.search(
            query_embedding.astype('float32'),
            k
        )

        # Retrieve cases with scores
        results = []
        for idx, score in zip(indices[0], scores[0]):
            if idx < len(self.cases):
                results.append((self.cases[idx], float(score)))

        return results

    def save(self, directory: str):
        """
        Save the index and cases to disk.

        Args:
            directory: Directory to save files
        """
        os.makedirs(directory, exist_ok=True)

        # Save FAISS index
        index_path = os.path.join(directory, "faiss_index.bin")
        faiss.write_index(self.index, index_path)

        # Save cases
        cases_path = os.path.join(directory, "cases.pkl")
        with open(cases_path, 'wb') as f:
            pickle.dump(self.cases, f)

        print(f"✓ Saved index to {directory}")

    def load(self, directory: str):
        """
        Load the index and cases from disk.

        Args:
            directory: Directory containing saved files
        """
        # Load FAISS index
        index_path = os.path.join(directory, "faiss_index.bin")
        self.index = faiss.read_index(index_path)

        # Load cases
        cases_path = os.path.join(directory, "cases.pkl")
        with open(cases_path, 'rb') as f:
            self.cases = pickle.load(f)

        print(f"✓ Loaded index with {self.index.ntotal} vectors")


def build_vector_database(
    data_file: str = "synthetic_clinical_notes.json",
    output_dir: str = "vector_db"
):
    """
    Build and save vector database from synthetic data.

    Args:
        data_file: Path to synthetic data JSON file
        output_dir: Directory to save the vector DB
    """
    print("\n=== Building Medical Vector Database ===\n")

    # Load synthetic data
    print(f"Loading data from {data_file}...")
    cases = load_synthetic_data(data_file)
    print(f"✓ Loaded {len(cases)} cases")

    # Initialize embedding model
    embedding_model = MedicalEmbeddingModel()

    # Create vector DB
    vector_db = MedicalVectorDB(embedding_model)

    # Build index
    vector_db.build_index(cases, save_path=output_dir)

    return vector_db


def test_vector_search():
    """
    Test the vector database with sample queries.
    """
    print("\n=== Testing Vector Search ===\n")

    # Load or build database
    try:
        embedding_model = MedicalEmbeddingModel()
        vector_db = MedicalVectorDB(embedding_model)
        vector_db.load("vector_db")
    except Exception as e:
        print(f"Could not load existing database: {e}")
        print("Building new database...")
        vector_db = build_vector_database()

    # Test queries
    test_queries = [
        "I have a bad headache and fever for 2 days",
        "Chest pain and difficulty breathing",
        "Severe stomach pain and nausea",
    ]

    for query in test_queries:
        print(f"\nQuery: '{query}'")
        print("-" * 80)

        results = vector_db.search(query, k=3)

        for i, (case, score) in enumerate(results, 1):
            print(f"\n{i}. Similarity: {score:.4f}")
            print(f"   Diagnosis: {case['diagnosis']}")
            print(f"   Symptoms: {case['symptoms'][:100]}...")
            print(f"   Prescriptions: {[rx['medication'] for rx in case['prescriptions']]}")


if __name__ == "__main__":
    # Build database
    vector_db = build_vector_database()

    # Test search
    test_vector_search()
