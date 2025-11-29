# Training pipeline for the ML components

import asyncio
import sys


def main():
    print("=" * 60)
    print("ML TRAINING PIPELINE")
    print("=" * 60)

    # Step 1: Load real data from Kaggle datasets
    print("\nStep 1: Load training data from Kaggle datasets")
    from data.load_kaggle_data import save_training_data, load_training_data

    try:
        cases = load_training_data()
        print(f"Loaded existing data: {len(cases)} cases")
    except FileNotFoundError:
        print("Generating training data from Kaggle CSVs...")
        cases = save_training_data()

    if not cases:
        print("No training data available")
        return

    # Step 2: Build vector DB
    print("\nStep 2: Build vector database")
    from models.vector_db import MedicalVectorDB
    from models.embedding_model import MedicalEmbeddingModel

    embedding_model = MedicalEmbeddingModel()
    vector_db = MedicalVectorDB(embedding_model)
    vector_db.build_index(cases, save_path="vector_db")

    # test
    results = vector_db.search("fever and cough", k=2)
    print(f"Test search: {results[0][0]['diagnosis']} (score: {results[0][1]:.3f})")

    # Step 3: Train classifier
    print("\nStep 3: Train classifier")
    from models.classifier import DiagnosisPredictor

    predictor = DiagnosisPredictor(embedding_model)
    predictor.train(cases, epochs=50, batch_size=32)
    predictor.save("trained_models")

    # test
    preds = predictor.predict("fever and fatigue", top_k=3)
    print(f"Test prediction: {preds[0][0]} ({preds[0][1]*100:.1f}%)")

    print("\n" + "=" * 60)
    print("TRAINING COMPLETE")
    print("=" * 60)
    print("\nFiles created:")
    print("  - data/clinical_cases.json")
    print("  - vector_db/")
    print("  - trained_models/")
    print("\nRun: python main.py")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nInterrupted")
        sys.exit(1)
