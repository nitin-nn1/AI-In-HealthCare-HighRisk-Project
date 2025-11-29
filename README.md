# Prescription Recommendation System

AI medical assistant that analyzes symptoms and recommends prescriptions using a hybrid ML + LLM approach.

## Team: The Vital Duo
- Nitin Nagavel
- Jason Smith

## What it Does

Takes patient symptoms as input and provides:
- Diagnosis prediction with confidence scores
- Similar cases from training data
- Prescription recommendations

## Data Sources

Training data from Kaggle:
- Disease Symptoms and Patient Profile Dataset (symptoms -> diagnosis)
- Drug Prescription to Disease Dataset (diagnosis -> drugs)

## Tech Stack

**Backend:** FastAPI, Python, PyTorch, FAISS, Azure OpenAI (GPT-5-mini)

**Frontend:** React, Material-UI, Vite

## How it Works

1. User enters symptoms
2. System generates embeddings using sentence-transformers
3. RAG retrieves similar cases from vector database
4. Neural network classifier predicts diagnosis
5. LLM synthesizes final recommendation

## Setup

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# configure .env with Azure credentials
cp .env.example .env

# train ML models (first time)
python train_pipeline.py

# run server
python main.py
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Environment Variables

Create `backend/.env`:
```
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your-key
AZURE_OPENAI_DEPLOYMENT=gpt-45-mini
AZURE_OPENAI_API_VERSION=2024-02-15-preview
```

## API Endpoints

- `GET /health` - Health check
- `POST /api/analyze-symptoms` - Main endpoint (hybrid ML + LLM)
- `POST /api/analyze-symptoms-simple` - LLM only

## Project Structure

```
backend/
  main.py              - FastAPI server
  hybrid_inference.py  - Combined RAG + ML + LLM
  azure_client.py      - Azure OpenAI client
  train_pipeline.py    - ML training script
  models/
    classifier.py      - Neural network
    embedding_model.py - Sentence transformers
    vector_db.py       - FAISS vector store
  data/
    load_kaggle_data.py                          - Data loader
    Disease_symptom_and_patient_profile_dataset.csv
    drug_prescriptions_to_disease.csv

frontend/
  src/
    components/  - React components
    services/    - API client
```

## Disclaimer

This is a class project for AI in Healthcare. Not a substitute for professional medical advice.
