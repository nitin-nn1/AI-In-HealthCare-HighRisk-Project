# Vector database using FAISS for similarity search

import os
import pickle
import numpy as np
import faiss
from models.embedding_model import MedicalEmbeddingModel
from data.generate_synthetic_data import load_synthetic_data


class MedicalVectorDB:
    def __init__(self, embedding_model=None):
        self.embedding_model = embedding_model or MedicalEmbeddingModel()
        self.index = None
        self.cases = []
        self.embedding_dim = self.embedding_model.embedding_dim

    def build_index(self, cases, save_path=None):
        print(f"Building vector index from {len(cases)} cases...")
        self.cases = cases

        symptom_texts = [case['symptoms'] for case in cases]
        print("Generating embeddings...")
        embeddings = self.embedding_model.encode(symptom_texts, show_progress=True)

        # FAISS index with inner product (cosine sim for normalized vectors)
        self.index = faiss.IndexFlatIP(self.embedding_dim)
        self.index.add(embeddings.astype('float32'))

        print(f"Index built with {self.index.ntotal} vectors")

        if save_path:
            self.save(save_path)

    def search(self, query, k=5):
        if self.index is None:
            raise ValueError("Index not built")

        query_embedding = self.embedding_model.encode(query)
        scores, indices = self.index.search(query_embedding.astype('float32'), k)

        results = []
        for idx, score in zip(indices[0], scores[0]):
            if idx < len(self.cases):
                results.append((self.cases[idx], float(score)))
        return results

    def save(self, directory):
        os.makedirs(directory, exist_ok=True)
        faiss.write_index(self.index, os.path.join(directory, "faiss_index.bin"))
        with open(os.path.join(directory, "cases.pkl"), 'wb') as f:
            pickle.dump(self.cases, f)
        print(f"Saved index to {directory}")

    def load(self, directory):
        self.index = faiss.read_index(os.path.join(directory, "faiss_index.bin"))
        with open(os.path.join(directory, "cases.pkl"), 'rb') as f:
            self.cases = pickle.load(f)
        print(f"Loaded index with {self.index.ntotal} vectors")


def build_vector_database(data_file="synthetic_clinical_notes.json", output_dir="vector_db"):
    print("\nBuilding vector database...")

    cases = load_synthetic_data(data_file)
    print(f"Loaded {len(cases)} cases")

    embedding_model = MedicalEmbeddingModel()
    vector_db = MedicalVectorDB(embedding_model)
    vector_db.build_index(cases, save_path=output_dir)

    return vector_db


if __name__ == "__main__":
    vector_db = build_vector_database()

    # test search
    print("\nTesting search...")
    queries = ["headache and fever", "chest pain", "stomach pain"]
    for q in queries:
        print(f"\nQuery: '{q}'")
        results = vector_db.search(q, k=2)
        for case, score in results:
            print(f"  {score:.4f} - {case['diagnosis']}")
