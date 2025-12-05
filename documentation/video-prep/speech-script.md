# Video Presentation Speech Script
## Hybrid AI Prescription Recommendation System
### Total Duration: ~5 minutes

---

## NITIN'S PART 1: Introduction (~1 minute)

Hello, I'm Nitin Nagavel, and together with my partner Jason Smith, we're presenting our Hybrid AI Prescription Recommendation System.

Healthcare professionals today face an overwhelming challenge. With thousands of possible diseases and an ever-expanding catalog of medications, physicians experience significant cognitive overload when trying to match patient symptoms with appropriate treatments. This problem gets worse as the demand for healthcare grows faster than the number of available providers.

To address this, we built an intelligent clinical decision support system that combines three AI approaches into one platform: a neural network for disease prediction, a vector database for retrieving similar historical cases, and a large language model for generating natural language recommendations.

What makes our system unique is that it doesn't just provide a diagnosis. It offers confidence scores, relevant prescriptions, and detailed clinical reasoning. This gives healthcare providers the context they need to make informed decisions quickly.

Now I'll hand it over to Jason to explain how we built it.

---

## JASON'S PART 1: Method (~1.5 minutes)

Thanks Nitin. Let me walk you through how our system works.

We trained our system on two publicly available datasets from Kaggle. The first contains 348 patient records with symptoms like fever, cough, fatigue, and difficulty breathing, along with demographic information. The second provides over fourteen thousand disease-to-drug associations. We merged these datasets to create 320 complete clinical cases spanning 96 different diagnoses, from common conditions like influenza and asthma to more serious ones like tuberculosis and stroke.

Our system has three main components that work together.

First, we use a sentence transformer model called MiniLM to convert symptom descriptions into numerical vectors. This captures semantic meaning, so phrases like "high fever with persistent cough" and "elevated temperature with dry coughing" are recognized as similar even though the words are different.

Second, these vectors are stored in an index using FAISS, a popular open-source library for similarity search. When a patient describes their symptoms, we retrieve the five most similar historical cases from our training data in milliseconds. This is our retrieval augmented generation component.

Third, we have a neural network classifier that predicts the top three most likely diagnoses with confidence percentages. It uses two hidden layers with dropout to prevent overfitting on our limited data.

Finally, both the similar cases and the classifier predictions are sent to a GPT model through Azure OpenAI. The language model synthesizes everything into a coherent recommendation with a diagnosis, prescriptions, and a clinical explanation.

Now back to Nitin for our results.

---

## NITIN'S PART 2: Results (~1.5 minutes)

Thanks Jason. Let me share what we achieved.

Our system successfully processes natural language symptom descriptions and returns structured recommendations. For example, when we input "fever, persistent cough, and fatigue," the system predicted Influenza with 78 percent confidence. It also suggested alternative diagnoses like Bronchitis at 12 percent and Common Cold at 6 percent. It recommended appropriate medications including Oseltamivir and Acetaminophen, and provided a detailed explanation of the clinical reasoning behind these suggestions.

In terms of metrics, we achieved a 92 percent match rate when merging our two datasets. The vector index retrieves similar cases in sub-millisecond time. Our trained classifier can distinguish between 96 disease categories. And the complete model package is only about 700 kilobytes, making it lightweight and easy to deploy.

One important design feature is graceful degradation. Our system operates in multiple modes. If the classifier fails, it falls back to using just the vector database plus the language model. If the vector database is unavailable, it uses the classifier plus language model. At minimum, it can operate in language-model-only mode. This ensures the system remains available even when individual components fail.

We also built a complete web application with a FastAPI backend and React frontend, allowing users to interact with the system through an intuitive interface.

Now Jason will discuss future directions.

---

## JASON'S PART 2: Future Directions (~1 minute)

Thanks Nitin. Let me talk about what we'd improve and where this project could go.

If we had more time, we would use a larger dataset like MIMIC-IV for better diagnostic coverage. We'd also include more detailed symptom information like severity, duration, and progression, rather than just yes-or-no indicators. And we'd implement more rigorous evaluation with proper train-validation-test splits.

Looking forward, there are several exciting directions this project could take.

First, we could expand input types to incorporate medical history, lab results, vital signs, and even imaging data for more nuanced recommendations.

Second, partnering with healthcare institutions to run clinical validation studies would help establish real-world utility and safety.

Third, integrating peer-reviewed medical literature into our retrieval system would provide evidence-based citations for recommendations.

Finally, evaluating performance across demographic groups would help ensure equitable recommendations, since training data often reflects historical healthcare disparities.

In conclusion, our hybrid AI system demonstrates that combining traditional machine learning with modern generative AI creates more capable and trustworthy medical assistants. While this is an educational prototype, the architecture points toward a future where AI augments physician expertise without replacing it.

Thank you for watching.

---

## TIMING SUMMARY

| Part | Speaker | Content | Duration |
|------|---------|---------|----------|
| 1 | Nitin | Introduction | ~1:00 |
| 2 | Jason | Method | ~1:30 |
| 3 | Nitin | Results | ~1:30 |
| 4 | Jason | Future Directions | ~1:00 |
| | | **Total** | **~5:00** |

---

## TIPS FOR RECORDING

- Speak at a natural pace, roughly 130-150 words per minute
- Pause briefly between major points
- Each speaker has two segments, making editing easier
- Consider showing the web app demo during the Results section
- The workflow diagram from the report works well during the Method section
