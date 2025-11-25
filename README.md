# Prescription Recommendation System

AI-powered medical assistant that analyzes symptoms and provides diagnosis with prescription recommendations using Azure OpenAI GPT-4.5-mini.

## Overview

The goal of this assignment is for you to take on a high-risk project that you always wanted to try but were afraid to fail. Here you can fail in your aim and still achieve a high score on your assignment. Grading will be based on your level of effort, not how great your results were. For this reason, we encourage you not to choose something that will be an easy task for you. Even if you will fail miserably in the end and produce no result or bad results, as long you have tried hard, you can still get a high score on this assignment.

## Learning Outcomes

- Design a project related to AI in healthcare.
- Use various technologies and methods to create an approach to solving a healthcare question.
- Write an ACM-style research report.
- Present the findings of your project in a recorded presentation.

## Team Name

The Vital Duo

## Team Members

- Nitin Nagavel
- Jason Smith

## Topic

Prescription Recommendation LLM Based on Diagnosis

## Objectives

- Build an LLM to recommend accurate prescriptions from user inputs (take symptoms and recommend a prescription)
- Use clinical notes to identify symptoms in (weighted clinical notes) to train model.
- Identify the diagnosis
- Provide prescription(s) based on diagnosis

## Output

- Create a website that will prompt the use to provide symptoms they are experiencing
- Analyze the symptoms and generate one or more diagnosis with a list of prescriptions
- Ensure alignment with real-world medical guidelines
- Evaluate safety, accuracy, and explainability

---

## Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **Azure OpenAI** - GPT-5-mini model
- **Python 3.9+** - Programming language

### Frontend
- **React 18** - UI framework
- **Material-UI v5** - Component library
- **Vite** - Build tool and dev server
- **Axios** - HTTP client

## Project Structure

```
aihealth-highrisk/
├── backend/             # FastAPI backend
│   ├── main.py          # API routes and app configuration
│   ├── azure_client.py  # Azure OpenAI integration
│   ├── prompts.py       # LLM system prompts
│   ├── requirements.txt # Python dependencies
│   ├── .env.example     # Example environment variables
│   └── README.md        # Backend documentation
├── frontend/            # React frontend
│   ├── src/
│   │   ├── components/  # React components
│   │   ├── services/    # API client
│   │   ├── App.jsx      # Root component
│   │   └── main.jsx     # Entry point
│   ├── package.json     # Node dependencies
│   ├── vite.config.js   # Vite configuration
│   └── README.md        # Frontend documentation
└── README.md            # This file
```

## Quick Start

### 1. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure Azure credentials
cp .env.example .env
# Edit .env with your Azure OpenAI credentials

# Run the server
python main.py
```

Backend will be available at `http://localhost:8000`

### 2. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

Frontend will be available at `http://localhost:5173`

## Azure AI Foundry Configuration

You need to set up the following in your `backend/.env` file:

```env
AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
AZURE_OPENAI_API_KEY=your-api-key-here
AZURE_OPENAI_DEPLOYMENT=gpt-45-mini
AZURE_OPENAI_API_VERSION=2024-02-15-preview
```

Get these values from your Azure AI Foundry deployment.

## Features

### Frontend Features
- 💬 **Chat Interface** - Conversational UI similar to Claude
- 📱 **Responsive Design** - Works on desktop and mobile
- 🔄 **Conversation History** - Maintains context across messages
- ⚠️ **Safety Disclaimers** - Clear warnings about educational purpose

### AI/ML Features
- 🧠 **Hybrid AI System** - Combines multiple ML/DL techniques
- 🔍 **RAG (Retrieval-Augmented Generation)** - Retrieves similar cases from vector database
- 🎯 **Neural Network Classifier** - Predicts diagnosis with confidence scores
- 📊 **Semantic Embeddings** - Uses sentence-transformers for symptom understanding
- 🤖 **LLM Synthesis** - GPT-5-mini generates final recommendations
- 📚 **Synthetic Data Training** - ML models trained on AI-generated clinical cases

### ML/DL Techniques Demonstrated
- **Transfer Learning** - Pre-trained medical text embeddings
- **Vector Similarity Search** - FAISS for nearest neighbor retrieval
- **Deep Learning** - Multi-layer perceptron for classification
- **Ensemble Methods** - Combining RAG + ML + LLM
- **Synthetic Data Generation** - LLM-based training data creation

## ML/DL Training Pipeline

Before using the system, you need to train the ML models:

```bash
cd backend

# Install ML dependencies
pip install -r requirements.txt

# Run complete training pipeline
python train_pipeline.py
```

This will:
1. **Generate synthetic clinical data** using GPT-5-mini
2. **Build vector database** with FAISS for similarity search
3. **Train neural network** classifier for diagnosis prediction
4. **Save all models** for inference

**Time estimate:** 10-30 minutes depending on dataset size

See `backend/ML_ARCHITECTURE.md` for detailed architecture documentation.

## Usage

1. Train ML models (see above) - **Required first time only**
2. Start backend server: `cd backend && python main.py`
3. Start frontend server: `cd frontend && npm run dev`
4. Open browser to `http://localhost:5173`
5. Type symptoms and receive:
   - ML classifier predictions with confidence scores
   - Similar cases from RAG retrieval
   - LLM-generated comprehensive analysis

## Safety & Disclaimers

⚠️ **Important**: This system is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare provider before making any medical decisions.

## Development

### API Endpoints

- `GET /` - Root endpoint
- `GET /health` - Health check
- `POST /api/analyze-symptoms` - **Hybrid system** (RAG + ML + LLM)
- `POST /api/analyze-symptoms-simple` - LLM-only (for comparison)

### ML/DL Architecture

```
User Symptoms → Embeddings → RAG Retrieval (FAISS)
                ↓                     ↓
         ML Classifier          Similar Cases
                ↓                     ↓
              Predictions → Enriched Context
                                     ↓
                                LLM Synthesis
                                     ↓
                         Final Recommendation
```

**Key Components:**
- `data/generate_synthetic_data.py` - Synthetic data generation
- `models/embedding_model.py` - Sentence-transformers embeddings
- `models/vector_db.py` - FAISS vector database for RAG
- `models/classifier.py` - PyTorch neural network classifier
- `hybrid_inference.py` - Combines all components

See `backend/ML_ARCHITECTURE.md` for detailed documentation.

### Adding New Features

- **ML Models**: Add new models in `models/` directory
- **Training**: Modify `train_pipeline.py`
- **Inference**: Update `hybrid_inference.py`
- **Frontend**: Add new components in `src/components/`

## License

Educational project for AI in Healthcare course.

## Contributors

- Nitin Nagavel
- Jason Smith