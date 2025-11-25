#!/usr/bin/env python3
"""
System Health Check

Verifies that all ML/DL components are properly set up and trained.
"""

import os
import sys


def check_file(path, description):
    """Check if file exists."""
    exists = os.path.exists(path)
    status = "✓" if exists else "✗"
    print(f"{status} {description}: {path}")
    return exists


def check_directory(path, description):
    """Check if directory exists and list contents."""
    exists = os.path.exists(path)
    status = "✓" if exists else "✗"
    print(f"{status} {description}: {path}")
    if exists and os.path.isdir(path):
        files = os.listdir(path)
        if files:
            print(f"    Contains: {', '.join(files[:5])}")
        else:
            print("    (empty directory)")
    return exists


def main():
    print("=" * 80)
    print("PRESCRIPTION RECOMMENDATION SYSTEM - HEALTH CHECK")
    print("=" * 80)
    print()

    all_good = True

    # Check environment variables
    print("\n📋 ENVIRONMENT VARIABLES")
    print("-" * 80)
    env_vars = [
        "AZURE_OPENAI_ENDPOINT",
        "AZURE_OPENAI_API_KEY",
        "AZURE_OPENAI_DEPLOYMENT",
    ]
    for var in env_vars:
        value = os.getenv(var)
        if value:
            print(f"✓ {var}: {'*' * 10} (set)")
        else:
            print(f"✗ {var}: NOT SET")
            all_good = False

    # Check Python dependencies
    print("\n📦 PYTHON DEPENDENCIES")
    print("-" * 80)
    dependencies = [
        ("fastapi", "FastAPI"),
        ("torch", "PyTorch"),
        ("transformers", "Transformers"),
        ("sentence_transformers", "Sentence Transformers"),
        ("faiss", "FAISS"),
        ("sklearn", "Scikit-learn"),
    ]

    for module_name, description in dependencies:
        try:
            __import__(module_name)
            print(f"✓ {description}: installed")
        except ImportError:
            print(f"✗ {description}: NOT INSTALLED")
            all_good = False

    # Check training data
    print("\n📊 TRAINING DATA")
    print("-" * 80)
    data_file = "data/synthetic_clinical_notes.json"
    if check_file(data_file, "Synthetic clinical notes"):
        try:
            import json
            with open(data_file, 'r') as f:
                data = json.load(f)
            print(f"    Contains: {len(data)} clinical cases")
        except Exception as e:
            print(f"    Error loading data: {e}")
            all_good = False
    else:
        all_good = False

    # Check vector database
    print("\n🔍 VECTOR DATABASE (RAG)")
    print("-" * 80)
    vdb_exists = check_directory("vector_db", "Vector database directory")
    if vdb_exists:
        check_file("vector_db/faiss_index.bin", "FAISS index")
        check_file("vector_db/cases.pkl", "Case metadata")
    else:
        all_good = False

    # Check trained models
    print("\n🧠 TRAINED MODELS")
    print("-" * 80)
    models_exist = check_directory("trained_models", "Models directory")
    if models_exist:
        check_file("trained_models/classifier.pth", "PyTorch classifier")
        check_file("trained_models/label_encoder.pkl", "Label encoder")
    else:
        all_good = False

    # Summary
    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)

    if all_good:
        print("✅ All systems operational!")
        print("\nYou can now:")
        print("  1. Start backend: python main.py")
        print("  2. Start frontend: cd ../frontend && npm run dev")
        print("  3. Access the app at http://localhost:5173")
        return 0
    else:
        print("❌ System not ready.")
        print("\nRequired actions:")

        if not os.getenv("AZURE_OPENAI_API_KEY"):
            print("  1. Configure Azure credentials in .env file")

        if not os.path.exists("data/synthetic_clinical_notes.json"):
            print("  2. Generate training data: python train_pipeline.py")

        if not os.path.exists("vector_db"):
            print("  3. Build vector database: python train_pipeline.py")

        if not os.path.exists("trained_models"):
            print("  4. Train classifier: python train_pipeline.py")

        print("\nOr run the complete pipeline:")
        print("  python train_pipeline.py")
        return 1


if __name__ == "__main__":
    sys.exit(main())
