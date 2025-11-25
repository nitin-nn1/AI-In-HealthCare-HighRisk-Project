# Graceful Fallback System

The hybrid medical system now includes **intelligent graceful degradation** - it will work even if ML models aren't trained yet, automatically falling back to LLM-only mode.

## How It Works

### System States

The system can operate in multiple modes:

1. **HYBRID (RAG + ML + LLM)** - Full system
   - ✅ Vector database loaded
   - ✅ Neural network classifier loaded
   - ✅ LLM available
   - **Best performance**: Uses similar cases + ML predictions + LLM synthesis

2. **PARTIAL (RAG + LLM)** - Missing classifier
   - ✅ Vector database loaded
   - ❌ Neural network classifier not available
   - ✅ LLM available
   - **Good performance**: Uses similar cases + LLM synthesis

3. **PARTIAL (ML + LLM)** - Missing vector DB
   - ❌ Vector database not available
   - ✅ Neural network classifier loaded
   - ✅ LLM available
   - **Good performance**: Uses ML predictions + LLM synthesis

4. **LLM-ONLY (Models not trained)** - Fallback mode
   - ❌ Vector database not available
   - ❌ Neural network classifier not available
   - ✅ LLM available
   - **Basic performance**: Pure LLM without ML/RAG enhancement

### Automatic Detection

On startup, the system automatically:
1. Attempts to load embedding model
2. Attempts to load vector database
3. Attempts to load classifier
4. Logs the status of each component
5. Continues operation in best available mode

### Logging

All mode changes and component availability are logged to the console:

```
[HybridMedicalSystem] INFO: Initializing Hybrid Medical System...
[HybridMedicalSystem] INFO: ✓ Embedding model loaded
[HybridMedicalSystem] INFO: Attempting to load vector database...
[HybridMedicalSystem] WARNING: Could not load vector DB: [Errno 2] No such file or directory: 'vector_db/faiss_index.bin'
[HybridMedicalSystem] WARNING: ⚠️  RAG is DISABLED - System will not retrieve similar cases
[HybridMedicalSystem] INFO: Attempting to load diagnosis classifier...
[HybridMedicalSystem] WARNING: Could not load classifier: [Errno 2] No such file or directory: 'trained_models/classifier.pth'
[HybridMedicalSystem] WARNING: ⚠️  ML Classifier is DISABLED - System will not provide confidence scores
[HybridMedicalSystem] WARNING: ⚠️  System running in LLM-ONLY mode
[HybridMedicalSystem] WARNING: ⚠️  To enable full hybrid features, run: python train_pipeline.py
```

### Per-Request Logging

Each analysis request logs its operating mode:

```
[HybridMedicalSystem] WARNING: RAG requested but not available - skipping retrieval
[HybridMedicalSystem] WARNING: ML classifier requested but not available - skipping prediction
[HybridMedicalSystem] WARNING: Step 3: Generating recommendation (LLM-only mode - no ML/RAG data available)...
[HybridMedicalSystem] INFO: ✓ Analysis complete (mode: LLM-ONLY (Models not trained))
```

## Frontend Indicators

The UI displays the current system mode:

### Mode Badge
Each AI response includes a badge showing the operating mode:
- **Green badge "HYBRID (RAG + ML + LLM)"** - Full system operational
- **Yellow badge "PARTIAL (...)"** - Some features available
- **Orange outlined "LLM-ONLY (Models not trained)"** - Fallback mode

### Tooltips
Hover over the mode badge to see:
- What features are active
- Why the system is in current mode
- How to enable full features

### ML Predictions
When the classifier is available, shows:
- "ML Predictions:"
- List of diagnoses with confidence percentages
- Only displayed when classifier is trained

## Response Metadata

Every API response includes metadata:

```json
{
  "diagnosis": "...",
  "prescriptions": [...],
  "explanation": "...",
  "disclaimer": "...",
  "metadata": {
    "ml_predictions": [
      {"diagnosis": "Common Cold", "confidence": "87.3%"},
      {"diagnosis": "Flu", "confidence": "8.2%"}
    ],
    "similar_cases_count": 5,
    "rag_enabled": true,
    "classifier_enabled": true,
    "mode": "HYBRID (RAG + ML + LLM)"
  }
}
```

## Benefits

### For Development
- **No training required to start** - System works immediately
- **Test LLM integration first** - Verify Azure connection before ML training
- **Incremental development** - Add features one at a time

### For Users
- **Always operational** - Never crashes due to missing models
- **Clear status** - Know what features are active
- **Graceful degradation** - Best possible service with available resources

### For Debugging
- **Detailed logging** - Track component initialization
- **Mode visibility** - See exactly what's running
- **Error clarity** - Know which component failed and why

## Training the Models

To enable full HYBRID mode:

```bash
cd backend
python train_pipeline.py
```

This will:
1. Generate synthetic training data
2. Build vector database
3. Train neural network classifier
4. Save all models

After training, **restart the backend server** to load the new models.

## Checking System Status

Run the health check script:

```bash
cd backend
python check_system.py
```

Output example:
```
================================================================================
PRESCRIPTION RECOMMENDATION SYSTEM - HEALTH CHECK
================================================================================

📋 ENVIRONMENT VARIABLES
--------------------------------------------------------------------------------
✓ AZURE_OPENAI_ENDPOINT: ********** (set)
✓ AZURE_OPENAI_API_KEY: ********** (set)
✓ AZURE_OPENAI_DEPLOYMENT: ********** (set)

📦 PYTHON DEPENDENCIES
--------------------------------------------------------------------------------
✓ FastAPI: installed
✓ PyTorch: installed
✓ Transformers: installed
✓ Sentence Transformers: installed
✓ FAISS: installed
✓ Scikit-learn: installed

📊 TRAINING DATA
--------------------------------------------------------------------------------
✗ Synthetic clinical notes: data/synthetic_clinical_notes.json

🔍 VECTOR DATABASE (RAG)
--------------------------------------------------------------------------------
✗ Vector database directory: vector_db

🧠 TRAINED MODELS
--------------------------------------------------------------------------------
✗ Models directory: trained_models

================================================================================
SUMMARY
================================================================================
❌ System not ready.

Required actions:
  2. Generate training data: python train_pipeline.py
  3. Build vector database: python train_pipeline.py
  4. Train classifier: python train_pipeline.py

Or run the complete pipeline:
  python train_pipeline.py
```

## Use Cases

### Scenario 1: First Setup
User hasn't trained models yet.
- **System**: LLM-ONLY mode
- **UI**: Shows orange warning badge
- **Behavior**: Works but without ML enhancement
- **Action**: User can train models when ready

### Scenario 2: Development
Testing LLM integration before ML training.
- **System**: LLM-ONLY mode
- **UI**: Clear indication of mode
- **Behavior**: Full functionality for LLM testing
- **Action**: Continue development, train later

### Scenario 3: Partial Training
User trained classifier but not vector DB.
- **System**: PARTIAL (ML + LLM)
- **UI**: Shows ML predictions, no similar cases
- **Behavior**: ML confidence scores available
- **Action**: Build vector DB when needed

### Scenario 4: Production
All models trained and loaded.
- **System**: HYBRID mode
- **UI**: Green badge, ML predictions, similar cases
- **Behavior**: Full hybrid AI system
- **Action**: System at peak performance

## Error Prevention

The graceful fallback prevents:
- ❌ Crashes from missing files
- ❌ Import errors from uninitialized models
- ❌ Confusing error messages
- ❌ System downtime during training

Instead provides:
- ✅ Clear logging of availability
- ✅ Continued operation
- ✅ User-friendly status indicators
- ✅ Helpful instructions

## Implementation Details

### Backend Changes
- **Logging system**: Python logging module with custom formatter
- **Try-except blocks**: Around each model loading step
- **Status flags**: `rag_enabled`, `classifier_enabled`
- **Mode detection**: `_get_system_mode()` method
- **Graceful skips**: Check flags before using features

### Frontend Changes
- **Metadata display**: Shows system mode and ML predictions
- **Mode badge**: Color-coded status indicator
- **Tooltips**: Explanatory hover text
- **Conditional rendering**: Only shows available features

### API Changes
- **Metadata field**: Added to DiagnosisResponse
- **Mode string**: Included in every response
- **Empty arrays**: Safe defaults when features unavailable

## Best Practices

1. **Check logs on startup** - Verify which mode is active
2. **Train models once** - Run train_pipeline.py after setup
3. **Restart after training** - Reload models by restarting server
4. **Monitor mode in UI** - Watch for unexpected fallbacks
5. **Use check_system.py** - Verify system health regularly
