# Quick Start Guide - Hybrid ML/DL System

This guide will get your complete ML/DL prescription recommendation system up and running.

## Prerequisites Check

- [ ] Python 3.9+ installed
- [ ] Node.js installed (WSL version, not Windows)
- [ ] Azure AI Foundry GPT-5-mini credentials
- [ ] At least 2GB free disk space
- [ ] Terminal access

## Step 1: Install Backend Dependencies (5 minutes)

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install all dependencies (including ML libraries)
pip install -r requirements.txt
```

This installs:
- FastAPI for API
- PyTorch for neural networks
- sentence-transformers for embeddings
- FAISS for vector search
- scikit-learn for ML utilities

## Step 2: Configure Azure Credentials (2 minutes)

```bash
cd backend

# Create .env file from template
cp .env.example .env

# Edit .env and add your credentials
nano .env  # or use any text editor
```

Required values:
```env
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your-api-key
AZURE_OPENAI_DEPLOYMENT=gpt-5-mini
AZURE_OPENAI_API_VERSION=2024-02-15-preview
```

## Step 3: Train ML Models (10-30 minutes)

```bash
cd backend
source venv/bin/activate

# Run training pipeline
python train_pipeline.py
```

You'll be prompted:
```
How many cases to generate? (recommended: 100-500, default: 100):
```

**Recommendations:**
- **Quick test:** 50 cases (~10 mins)
- **Demo:** 100 cases (~15 mins)
- **Production:** 500 cases (~30 mins)

The pipeline will:
1. ✅ Generate synthetic clinical data using GPT-5-mini
2. ✅ Create embeddings for all cases
3. ✅ Build FAISS vector index
4. ✅ Train neural network classifier
5. ✅ Save all models

**Files created:**
- `data/synthetic_clinical_notes.json`
- `vector_db/faiss_index.bin`
- `vector_db/cases.pkl`
- `trained_models/classifier.pth`
- `trained_models/label_encoder.pkl`

## Step 4: Start Backend Server (1 minute)

```bash
cd backend
source venv/bin/activate
python main.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

Keep this terminal open!

## Step 5: Install Frontend Dependencies (5 minutes)

**Open a NEW terminal** (keep backend running):

```bash
cd frontend

# Make sure you're using WSL Node.js, not Windows
# Load nvm if needed:
export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] && \. "$NVM_DIR/nvm.sh"

# Install dependencies
npm install
```

## Step 6: Start Frontend Server (1 minute)

```bash
cd frontend
npm run dev
```

You should see:
```
VITE v5.4.21  ready in 150 ms

➜  Local:   http://localhost:5173/
```

## Step 7: Test the System

1. Open browser to `http://localhost:5173`
2. You should see the chat interface
3. Try a test symptom:

```
I have a severe headache with fever for 2 days and body aches
```

4. Observe the response includes:
   - ML classifier predictions with confidence scores
   - Retrieved similar cases
   - LLM-generated comprehensive analysis

## Verification Checklist

- [ ] Backend shows "Application startup complete"
- [ ] Frontend shows chat interface at localhost:5173
- [ ] Test message returns response with diagnosis
- [ ] Response includes ML predictions in metadata
- [ ] No errors in backend terminal

## Troubleshooting

### Backend won't start
```bash
# Check Python version
python --version  # Should be 3.9+

# Reinstall dependencies
pip install -r requirements.txt

# Check for missing models
ls -la data/ models/ vector_db/ trained_models/
```

### Frontend won't start
```bash
# Make sure using WSL Node.js
which npm  # Should NOT show /mnt/c/...

# Reinstall Node.js in WSL if needed
nvm install 20
nvm use 20

# Clear and reinstall
rm -rf node_modules package-lock.json
npm install
```

### "Models not found" error
```bash
# You need to run training first!
cd backend
python train_pipeline.py
```

### API connection error
```bash
# Check backend is running on port 8000
curl http://localhost:8000

# Check CORS settings in backend/main.py
# Should allow localhost:5173
```

## What's Happening Under the Hood

When you submit symptoms:

1. **Embedding Model** converts text to 384-dim vector
2. **FAISS** searches vector database for top-5 similar cases
3. **Neural Network** predicts top-3 diagnoses with confidence
4. **Hybrid System** combines RAG results + ML predictions
5. **GPT-5-mini** synthesizes final recommendation
6. **Frontend** displays comprehensive results

## Next Steps

### For Development
- Modify prompts in `backend/prompts.py`
- Adjust classifier architecture in `models/classifier.py`
- Add more medical conditions to `data/generate_synthetic_data.py`

### For Evaluation
- Compare hybrid vs LLM-only accuracy
- Measure classifier performance metrics
- Evaluate RAG retrieval quality
- Test with diverse symptom inputs

### For Research Paper
- Document ML/DL techniques used
- Create comparison tables
- Generate performance metrics
- Explain ensemble approach

## Performance Tips

- **Faster training:** Use fewer cases (50-100)
- **Better accuracy:** Use more cases (500+)
- **GPU acceleration:** Change `faiss-cpu` to `faiss-gpu` in requirements.txt
- **Faster embeddings:** Use smaller model in `embedding_model.py`

## Getting Help

Check these files for detailed information:
- `backend/ML_ARCHITECTURE.md` - Complete ML/DL documentation
- `backend/README.md` - Backend API details
- `frontend/README.md` - Frontend component guide
- `SETUP_GUIDE.md` - Detailed setup instructions

## Common Issues

**Issue:** "No module named 'torch'"
**Solution:** Make sure you activated venv: `source venv/bin/activate`

**Issue:** "Address already in use"
**Solution:** Kill existing process: `lsof -ti:8000 | xargs kill -9`

**Issue:** "CUDA out of memory"
**Solution:** Reduce batch size in classifier.py or use CPU only

**Issue:** Empty LLM responses
**Solution:** Increase max_completion_tokens in hybrid_inference.py

## Success!

If everything works, you now have:
✅ A complete ML/DL hybrid system
✅ Trained models for inference
✅ Working frontend and backend
✅ Demonstrable AI techniques for your project

Ready to demonstrate:
- Synthetic data generation
- Transfer learning with embeddings
- Neural network classification
- Vector similarity search (RAG)
- Ensemble AI approach
