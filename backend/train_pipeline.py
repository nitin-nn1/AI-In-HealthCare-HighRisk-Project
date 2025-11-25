"""
Complete ML/DL Training Pipeline

Orchestrates the full training process:
1. Generate synthetic clinical data using LLM
2. Build vector database for RAG
3. Train neural network classifier
4. Save all models for inference

Run this script to prepare the hybrid system.
"""

import asyncio
import os
import sys


async def main():
    """
    Run the complete training pipeline.
    """
    print("=" * 80)
    print("PRESCRIPTION RECOMMENDATION SYSTEM - ML/DL TRAINING PIPELINE")
    print("=" * 80)
    print()

    # Step 1: Generate synthetic data
    print("\n" + "=" * 80)
    print("STEP 1: Generating Synthetic Clinical Data")
    print("=" * 80)
    print("\nThis will use GPT-5-mini to generate realistic clinical cases.")
    print("Each case includes symptoms, diagnosis, and prescriptions.\n")

    num_cases = input("How many cases to generate? (recommended: 100-500, default: 100): ").strip()
    num_cases = int(num_cases) if num_cases else 100

    from data.generate_synthetic_data import generate_dataset
    cases = await generate_dataset(num_cases=num_cases)

    if not cases:
        print("\n❌ Failed to generate data. Exiting.")
        return

    # Step 2: Build vector database
    print("\n" + "=" * 80)
    print("STEP 2: Building Vector Database for RAG")
    print("=" * 80)
    print("\nCreating embeddings and FAISS index for similarity search...")

    from models.vector_db import build_vector_database
    vector_db = build_vector_database(
        data_file="synthetic_clinical_notes.json",
        output_dir="vector_db"
    )

    # Test vector search
    print("\n--- Testing Vector Search ---")
    test_query = "headache and fever"
    results = vector_db.search(test_query, k=3)
    print(f"\nQuery: '{test_query}'")
    print(f"Found {len(results)} similar cases")
    for i, (case, score) in enumerate(results[:2], 1):
        print(f"\n  {i}. Similarity: {score:.4f}")
        print(f"     Diagnosis: {case['diagnosis']}")

    # Step 3: Train classifier
    print("\n" + "=" * 80)
    print("STEP 3: Training Neural Network Classifier")
    print("=" * 80)
    print("\nTraining a multi-layer perceptron for diagnosis prediction...")

    from data.generate_synthetic_data import load_synthetic_data
    from models.classifier import DiagnosisPredictor

    cases = load_synthetic_data()
    predictor = DiagnosisPredictor()

    # Train with more epochs for better accuracy
    predictor.train(cases, epochs=50, batch_size=32)

    # Save model
    predictor.save("trained_models")

    # Test predictions
    print("\n--- Testing Classifier ---")
    test_symptoms = "severe headache with fever and body aches"
    predictions = predictor.predict(test_symptoms, top_k=3)
    print(f"\nTest symptoms: '{test_symptoms}'")
    print("Predictions:")
    for diagnosis, prob in predictions:
        print(f"  {prob*100:.1f}% - {diagnosis}")

    # Step 4: Summary
    print("\n" + "=" * 80)
    print("TRAINING COMPLETE!")
    print("=" * 80)
    print("\n✓ Synthetic data generated and saved")
    print("✓ Vector database built (FAISS + embeddings)")
    print("✓ Neural network classifier trained")
    print("\nYour hybrid system is ready!")
    print("\nGenerated files:")
    print("  - data/synthetic_clinical_notes.json")
    print("  - vector_db/faiss_index.bin")
    print("  - vector_db/cases.pkl")
    print("  - trained_models/classifier.pth")
    print("  - trained_models/label_encoder.pkl")
    print("\nTo use the system:")
    print("  1. Start the backend: python main.py")
    print("  2. Start the frontend: npm run dev")
    print("  3. Test the hybrid inference with your symptoms!")
    print()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\nTraining interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Error during training: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
