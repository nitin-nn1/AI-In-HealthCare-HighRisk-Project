# Training pipeline for the ML components

import asyncio
import sys


async def main():
    print("=" * 60)
    print("ML TRAINING PIPELINE")
    print("=" * 60)

    # Step 1: Generate data
    print("\nStep 1: Generate synthetic data")
    num_cases = input("How many cases? (default 100): ").strip()
    num_cases = int(num_cases) if num_cases else 100

    from data.generate_synthetic_data import generate_dataset
    cases = await generate_dataset(num_cases=num_cases)

    if not cases:
        print("Failed to generate data")
        return

    # Step 2: Build vector DB
    print("\nStep 2: Build vector database")
    from models.vector_db import build_vector_database
    vector_db = build_vector_database(
        data_file="synthetic_clinical_notes.json",
        output_dir="vector_db"
    )

    # quick test
    results = vector_db.search("headache and fever", k=2)
    print(f"Test search found {len(results)} results")

    # Step 3: Train classifier
    print("\nStep 3: Train classifier")
    from data.generate_synthetic_data import load_synthetic_data
    from models.classifier import DiagnosisPredictor

    cases = load_synthetic_data()
    predictor = DiagnosisPredictor()
    predictor.train(cases, epochs=50, batch_size=32)
    predictor.save("trained_models")

    # test
    preds = predictor.predict("headache with fever", top_k=3)
    print(f"Test prediction: {preds[0][0]} ({preds[0][1]*100:.1f}%)")

    print("\n" + "=" * 60)
    print("TRAINING COMPLETE")
    print("=" * 60)
    print("\nGenerated files:")
    print("  - data/synthetic_clinical_notes.json")
    print("  - vector_db/")
    print("  - trained_models/")
    print("\nRun: python main.py to start the server")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nInterrupted")
        sys.exit(1)
