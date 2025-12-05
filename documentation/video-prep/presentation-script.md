# Video Presentation Script
## Hybrid AI Prescription Recommendation System
### Presenters: Nitin Nagavel & Jason Smith
### Duration: ~5 minutes

---

## Introduction (1 minute)
**Speaker: Nitin**

Hello, I'm Nitin Nagavel, and together with my partner Jason Smith, we're presenting our Hybrid AI Prescription Recommendation System.

**The Problem:**
Healthcare professionals today face an overwhelming challenge. With thousands of possible diseases and an ever-expanding catalog of medications, physicians experience significant cognitive overload when trying to match patient symptoms with appropriate treatments. This problem is compounded by the global shortage of healthcare providers relative to the growing population needing medical attention.

**Our Solution:**
We built an intelligent clinical decision support system that combines three distinct AI approaches into one unified platform:
1. A neural network classifier for disease prediction
2. A semantic vector database for retrieving similar historical cases
3. A large language model for synthesizing recommendations in natural language

**Why It Matters:**
Our hybrid approach doesn't just provide a diagnosis—it offers confidence scores, relevant prescriptions, and detailed clinical reasoning. This gives healthcare providers the context they need to make informed decisions quickly, ultimately improving patient care.

---

## Method (1.5 minutes)
**Speaker: Jason**

Let me walk you through how our system works.

**Data Sources:**
We trained our system on two publicly available Kaggle datasets:
- The first contains 348 patient records with symptoms like fever, cough, fatigue, and difficulty breathing, along with demographic information
- The second provides over 14,000 disease-to-drug associations

We merged these datasets using partial string matching, creating 320 complete clinical cases spanning 96 different diagnoses—from common conditions like influenza and asthma to more serious ones like tuberculosis and stroke.

**The Three-Component Architecture:**

*Component 1: Embedding Model*
We use the MiniLM sentence transformer to convert symptom descriptions into 384-dimensional vectors. This captures semantic meaning, so "high fever with persistent cough" and "temperature with dry coughing" are recognized as similar.

*Component 2: Vector Database for Similar Case Retrieval*
These embeddings are stored in a vector index using FAISS, a popular open-source library for similarity search. When a patient describes their symptoms, we retrieve the top 5 most similar historical cases in milliseconds. This is our RAG—Retrieval Augmented Generation—component.

*Component 3: Neural Network Classifier*
Simultaneously, a multi-layer perceptron trained on our data predicts the top 3 most likely diagnoses with confidence scores. The network uses two hidden layers with dropout regularization to prevent overfitting.

*Final Synthesis:*
Both the similar cases and ML predictions are fed into a GPT model via Azure OpenAI, which synthesizes everything into a coherent recommendation with diagnosis, prescriptions, and clinical explanation.

---

## Results (1.5 minutes)
**Speaker: Nitin**

Let me share what we achieved.

**System Capabilities:**
Our system successfully processes natural language symptom descriptions and returns structured recommendations. For example, when given "fever, persistent cough, and fatigue," the system:
- Predicted Influenza with 78% confidence
- Suggested alternative diagnoses: Bronchitis at 12%, Common Cold at 6%
- Recommended appropriate medications including Oseltamivir and Acetaminophen
- Provided a detailed explanation of the clinical reasoning

**Key Metrics:**
- We achieved a 92% match rate when merging our two datasets
- The FAISS index retrieves similar cases in sub-millisecond time
- Our trained classifier distinguishes between 96 disease categories
- The complete model package is only about 700KB, making it lightweight and deployable

**Graceful Degradation:**
One important design feature: our system operates in multiple modes. If the classifier fails, it falls back to RAG plus LLM. If the vector database is unavailable, it uses ML plus LLM. At minimum, it can operate in LLM-only mode. This ensures the system remains available even when components fail.

**Web Application:**
We built a complete full-stack application with a FastAPI backend and React frontend, allowing users to interact with the system through a clean, intuitive interface.

---

## Future Directions (1 minute)
**Speaker: Jason**

If we had more time, here's what we'd improve and where this project could go.

**What We'd Do Differently:**
- Use a larger, more comprehensive dataset like MIMIC-IV for better diagnostic coverage
- Include more detailed symptom information—severity, duration, progression—rather than just binary indicators
- Implement formal evaluation metrics with train/validation/test splits and clinical validation

**Future Directions:**

*Expanded Input Types:*
Incorporate medical history, lab results, vital signs, and even imaging data for more nuanced recommendations.

*Clinical Validation:*
Partner with healthcare institutions to run prospective studies comparing our recommendations against physician diagnoses.

*Knowledge Base Expansion:*
Integrate peer-reviewed medical literature and clinical practice guidelines into our RAG system to provide evidence-based citations.

*Fairness and Bias:*
Evaluate system performance across demographic groups to ensure equitable recommendations, since training data often reflects historical healthcare disparities.

**Closing:**
In conclusion, our hybrid AI system demonstrates that combining traditional machine learning with modern generative AI creates more capable and trustworthy medical assistants. While this is an educational prototype, the architecture points toward a future where AI augments—but never replaces—physician expertise.

Thank you for watching. We're happy to answer any questions.

---

## Speaker Assignment Summary

| Section | Speaker | Duration |
|---------|---------|----------|
| Introduction | Nitin | ~1 min |
| Method | Jason | ~1.5 min |
| Results | Nitin | ~1.5 min |
| Future Directions | Jason | ~1 min |
| **Total** | | **~5 min** |

---

## Visual Aids Suggestions

1. **Introduction:** Show the web application interface
2. **Method - Architecture:** Display the workflow diagram from the report (Figure 1)
3. **Method - Data:** Show a sample of the merged clinical cases
4. **Results:** Live demo or screenshots of system output
5. **Results - Modes:** Show the operating modes table
6. **Future Directions:** Bullet point slides

---

## Key Talking Points to Remember

- Emphasize the **hybrid** nature—three AI components working together
- Mention **confidence scores**—the system quantifies uncertainty
- Highlight **graceful degradation**—system stays available
- Note this is **educational**—always consult real healthcare providers
- The architecture is **modular** and **extensible**
