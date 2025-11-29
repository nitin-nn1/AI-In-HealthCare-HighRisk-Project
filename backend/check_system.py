#!/usr/bin/env python3
# Health check script

import os
import sys


def check_file(path, name):
    exists = os.path.exists(path)
    print(f"{'OK' if exists else 'MISSING'}: {name}")
    return exists


def main():
    print("System Health Check")
    print("-" * 40)

    ok = True

    # env vars
    print("\nEnvironment:")
    for var in ["AZURE_OPENAI_ENDPOINT", "AZURE_OPENAI_API_KEY", "AZURE_OPENAI_DEPLOYMENT"]:
        if os.getenv(var):
            print(f"  OK: {var}")
        else:
            print(f"  MISSING: {var}")
            ok = False

    # dependencies
    print("\nDependencies:")
    for mod in ["fastapi", "torch", "sentence_transformers", "faiss"]:
        try:
            __import__(mod)
            print(f"  OK: {mod}")
        except ImportError:
            print(f"  MISSING: {mod}")
            ok = False

    # files
    print("\nML Files:")
    ok &= check_file("data/synthetic_clinical_notes.json", "training data")
    ok &= check_file("vector_db/faiss_index.bin", "vector db")
    ok &= check_file("trained_models/classifier.pth", "classifier")

    print("\n" + "-" * 40)
    if ok:
        print("Ready. Run: python main.py")
    else:
        print("Not ready. Run: python train_pipeline.py")

    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
