
# ML/DL Architecture Documentation

## Overview

This prescription recommendation system uses a **hybrid architecture** combining multiple ML/DL techniques with a Large Language Model (LLM). This demonstrates an advanced ensemble approach that leverages the strengths of different AI methodologies.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│                        USER SYMPTOMS INPUT                          │
└────────────────────────────┬────────────────────────────────────────┘
                             │
                    ┌────────┴───────┐
                    │                │
         ┌──────────▼───────┐  ┌────▼──────────┐
         │ Symptom Embeddings│  │  RAG Retrieval│
         │  (BioBERT/SBERT)  │  │  Vector Search│
         └──────────┬────────┘  └────┬──────────┘
                    │                │
         ┌──────────▼───────┐  ┌────▼──────────┐
         │  ML Classifier    │  │ Similar Cases │
         │ (Neural Network)  │  │   (Top-K)     │
         └──────────┬────────┘  └────┬──────────┘
                    │                │
                    └────────┬───────┘
                             │
                    ┌────────▼──────────┐
                    │  Enriched Context │
                    │   (ML + RAG)      │
                    └────────┬──────────┘
                             │
                    ┌────────▼──────────┐
                    │   LLM (GPT-o1)    │
                    │  Final Synthesis  │
                    └────────┬──────────┘
                             │
                    ┌────────▼──────────┐
                    │ Final Recommendation│
                    │ with Prescriptions  │
                    └─────────────────────┘
```

## Components

### 1. Synthetic Data Generation

**File:** `data/generate_synthetic_data.py`

**ML Concept:** Data Augmentation, Synthetic Data Generation

**Description:**
- Uses GPT-5-mini (GPT-o1-mini) to generate realistic clinical cases
- Creates diverse training data covering multiple medical conditions
- Each case includes: symptoms, diagnosis, prescriptions, clinical reasoning

**Why it matters:**
- Real medical data is limited and privacy-sensitive
- Synthetic data enables model training without HIPAA concerns
- Demonstrates LLM capability for data augmentation

**Output:**
- `synthetic_clinical_notes.json` - Training dataset

### 2. Embedding Model

**File:** `models/embedding_model.py`

**ML Concepts:** Transfer Learning, Semantic Embeddings, Vector Representations

**Description:**
- Uses sentence-transformers (based on BERT architecture)
- Converts text symptoms into dense vector representations
- Captures semantic meaning (e.g., "headache" similar to "head pain")
- Enables mathematical operations on text

**Model:** `sentence-transformers/all-MiniLM-L6-v2`
- Pre-trained on large text corpus
- Fine-tuned for semantic similarity
- 384-dimensional embeddings

**Why it matters:**
- Enables similarity search and classification
- Captures medical domain semantics
- Foundation for both RAG and classifier

### 3. Vector Database (RAG Component)

**File:** `models/vector_db.py`

**ML Concepts:** Nearest Neighbors, Cosine Similarity, Information Retrieval

**Description:**
- Uses FAISS (Facebook AI Similarity Search)
- Stores embeddings of all training cases
- Performs efficient nearest neighbor search
- Retrieves similar cases for context

**Algorithm:** IndexFlatIP (Inner Product for cosine similarity)
- Exact search (not approximate)
- Handles normalized vectors
- Fast retrieval even with large databases

**Why it matters:**
- Implements RAG (Retrieval-Augmented Generation)
- Provides evidence-based context to LLM
- Improves accuracy by referencing similar cases

**Output:**
- `vector_db/faiss_index.bin` - FAISS index
- `vector_db/cases.pkl` - Case metadata

### 4. Neural Network Classifier

**File:** `models/classifier.py`

**ML Concepts:** Deep Learning, Multi-class Classification, Supervised Learning

**Description:**
- Multi-layer perceptron (MLP) neural network
- Predicts diagnosis from symptom embeddings
- Provides confidence scores for top-K predictions

**Architecture:**
```
Input Layer (384 dims)
    ↓
Dense (256) + ReLU + Dropout(0.3) + BatchNorm
    ↓
Dense (128) + ReLU + Dropout(0.3) + BatchNorm
    ↓
Output Layer (num_diagnoses)
    ↓
Softmax (probability distribution)
```

**Training Details:**
- Loss: Cross-Entropy
- Optimizer: Adam
- Epochs: 50
- Batch size: 32
- Train/Val split: 80/20

**Why it matters:**
- Demonstrates supervised deep learning
- Provides quantitative predictions with confidence
- Can be evaluated objectively (accuracy, F1-score)
- Complements LLM with structured predictions

**Output:**
- `trained_models/classifier.pth` - PyTorch model
- `trained_models/label_encoder.pkl` - Label mappings

### 5. Hybrid Inference System

**File:** `hybrid_inference.py`

**ML Concepts:** Ensemble Methods, Multi-model Fusion

**Description:**
Combines three AI components in a pipeline:

**Step 1: RAG Retrieval**
- Search vector DB for top-5 similar cases
- Provides real-world examples to LLM

**Step 2: ML Classification**
- Neural network predicts top-3 diagnoses
- Provides confidence scores

**Step 3: LLM Synthesis**
- Receives enriched context (RAG + ML predictions)
- Generates final recommendation with reasoning
- Explains diagnosis and prescriptions

**Why it matters:**
- Demonstrates ensemble approach
- Combines structured ML with generative AI
- Each component compensates for others' weaknesses:
  - RAG provides evidence
  - Classifier provides objectivity
  - LLM provides natural language and reasoning

## ML/DL Techniques Demonstrated

### 1. Transfer Learning
- Using pre-trained sentence-transformers
- Fine-tuned on medical domain indirectly via data

### 2. Embeddings & Vector Similarity
- Dense vector representations of text
- Cosine similarity for semantic matching
- Nearest neighbor search

### 3. Neural Networks
- Multi-layer perceptron architecture
- Backpropagation training
- Dropout and batch normalization for regularization

### 4. RAG (Retrieval-Augmented Generation)
- Vector database for information retrieval
- Context augmentation for LLM
- Evidence-based generation

### 5. Ensemble Methods
- Combining multiple models
- Leveraging different model strengths
- Hybrid AI approach

### 6. Classification
- Multi-class supervised learning
- Probability estimation
- Confidence scoring

### 7. Data Generation
- Synthetic data creation
- LLM-based augmentation
- Privacy-preserving training data

## Training Pipeline

Run the complete pipeline:

```bash
cd backend
python train_pipeline.py
```

This will:
1. Generate 100+ synthetic clinical cases
2. Build FAISS vector index
3. Train neural network classifier
4. Save all models

## Evaluation Metrics

### Classifier Metrics:
- **Accuracy**: Overall correct predictions
- **Precision/Recall/F1**: Per-diagnosis performance
- **Confusion Matrix**: Diagnosis prediction patterns

### RAG Metrics:
- **Retrieval Accuracy**: How often similar cases are relevant
- **Top-K Precision**: Quality of top retrieved cases

### Hybrid System:
- **End-to-end Accuracy**: Against medical guidelines
- **Explainability**: Can trace predictions through pipeline
- **Ablation Study**: Compare RAG-only, ML-only, LLM-only vs Hybrid

## Comparison: Simple LLM vs Hybrid System

| Aspect | Simple LLM | Hybrid System |
|--------|-----------|---------------|
| **Data Used** | None (prompt only) | Synthetic training data |
| **ML/DL** | None | Neural network + embeddings |
| **Evidence** | None | Similar case retrieval |
| **Quantitative** | No confidence scores | ML probabilities |
| **Explainability** | LLM reasoning only | ML predictions + RAG + LLM |
| **Educational Value** | Low (just API call) | High (demonstrates multiple techniques) |

## Future Enhancements

1. **Fine-tune embedding model** on medical corpus (PubMed)
2. **Add attention mechanisms** to weigh similar cases
3. **Implement confidence calibration** for better probability estimates
4. **Add severity scoring** with separate neural network
5. **Drug interaction checking** with knowledge graphs
6. **Multi-task learning** (diagnosis + severity + risk)

## References

- **Sentence-Transformers**: https://www.sbert.net/
- **FAISS**: https://github.com/facebookresearch/faiss
- **PyTorch**: https://pytorch.org/
- **RAG**: https://arxiv.org/abs/2005.11401
- **Transfer Learning**: https://cs231n.github.io/transfer-learning/
