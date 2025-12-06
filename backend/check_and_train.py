#!/usr/bin/env python
"""Check if models exist, run training if needed."""

import os
import subprocess
import sys

CLASSIFIER_PATH = "trained_models/classifier.pth"
VECTOR_DB_PATH = "vector_db/faiss_index.bin"

def main():
    classifier_exists = os.path.exists(CLASSIFIER_PATH)
    vector_db_exists = os.path.exists(VECTOR_DB_PATH)

    if classifier_exists and vector_db_exists:
        print("Models already exist, skipping training.")
        print(f"  - {CLASSIFIER_PATH}: OK")
        print(f"  - {VECTOR_DB_PATH}: OK")
        sys.exit(0)

    print("Models not found, running training pipeline...")
    if not classifier_exists:
        print(f"  - {CLASSIFIER_PATH}: MISSING")
    if not vector_db_exists:
        print(f"  - {VECTOR_DB_PATH}: MISSING")

    result = subprocess.run([sys.executable, "train_pipeline.py"], check=True)
    sys.exit(result.returncode)

if __name__ == "__main__":
    main()
