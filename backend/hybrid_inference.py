# Hybrid inference - combines RAG + ML classifier + LLM

import os
from typing import List, Dict, Tuple
from models.embedding_model import MedicalEmbeddingModel
from models.vector_db import MedicalVectorDB
from models.classifier import DiagnosisPredictor
from azure_client import client, AZURE_OPENAI_DEPLOYMENT


class HybridMedicalSystem:

    def __init__(self, vector_db_path="vector_db", classifier_path="trained_models"):
        self.rag_enabled = False
        self.classifier_enabled = False
        self.embedding_model = None
        self.vector_db = None
        self.classifier = None

        # load embedding model
        try:
            self.embedding_model = MedicalEmbeddingModel()
        except Exception as e:
            print(f"Warning: embedding model failed to load: {e}")
            return

        # load vector db
        self.vector_db = MedicalVectorDB(self.embedding_model)
        try:
            self.vector_db.load(vector_db_path)
            self.rag_enabled = True
        except Exception as e:
            print(f"Warning: vector db not loaded: {e}")

        # load classifier
        self.classifier = DiagnosisPredictor(self.embedding_model)
        try:
            self.classifier.load(classifier_path)
            self.classifier_enabled = True
        except Exception as e:
            print(f"Warning: classifier not loaded: {e}")

    async def analyze_symptoms(self, symptoms, conversation_history=None, use_rag=True, use_classifier=True):
        if conversation_history is None:
            conversation_history = []

        # RAG retrieval
        similar_cases = []
        if use_rag and self.rag_enabled:
            similar_cases = self.vector_db.search(symptoms, k=5)

        # ML classification
        ml_predictions = []
        if use_classifier and self.classifier_enabled:
            ml_predictions = self.classifier.predict(symptoms, top_k=3)

        # build prompt and call LLM
        enriched_prompt = self._build_enriched_prompt(symptoms, similar_cases, ml_predictions)
        llm_response = await self._call_llm(enriched_prompt, conversation_history)

        result = {
            "diagnosis": ml_predictions[0][0] if ml_predictions else "See analysis below",
            "prescriptions": self._extract_prescriptions(similar_cases),
            "explanation": llm_response,
            "disclaimer": "This is an AI-generated recommendation for educational purposes only. Always consult a licensed healthcare provider.",
            "metadata": {
                "ml_predictions": [
                    {"diagnosis": diag, "confidence": f"{prob*100:.1f}%"}
                    for diag, prob in ml_predictions
                ],
                "similar_cases_count": len(similar_cases),
                "rag_enabled": self.rag_enabled,
                "classifier_enabled": self.classifier_enabled,
                "mode": self._get_mode(),
            }
        }
        return result

    def _get_mode(self):
        if self.rag_enabled and self.classifier_enabled:
            return "HYBRID"
        elif self.rag_enabled:
            return "RAG + LLM"
        elif self.classifier_enabled:
            return "ML + LLM"
        return "LLM-ONLY"

    def _build_enriched_prompt(self, symptoms, similar_cases, ml_predictions):
        prompt_parts = [
            "You are a medical assistant analyzing patient symptoms.",
            "\n=== PATIENT SYMPTOMS ===",
            symptoms,
        ]

        # Add ML predictions
        if ml_predictions:
            prompt_parts.extend([
                "\n=== ML CLASSIFIER PREDICTIONS ===",
                "Our neural network classifier predicts the following diagnoses:",
            ])
            for i, (diagnosis, prob) in enumerate(ml_predictions, 1):
                prompt_parts.append(f"{i}. {diagnosis} (confidence: {prob*100:.1f}%)")

        # Add similar cases from RAG
        if similar_cases:
            prompt_parts.extend([
                "\n=== SIMILAR CASES FROM DATABASE ===",
                "Here are similar cases from our medical database:",
            ])
            for i, (case, similarity) in enumerate(similar_cases[:3], 1):
                prompt_parts.extend([
                    f"\nCase {i} (similarity: {similarity:.2f}):",
                    f"  Symptoms: {case['symptoms'][:150]}...",
                    f"  Diagnosis: {case['diagnosis']}",
                    f"  Prescriptions: {', '.join([rx['medication'] for rx in case['prescriptions'][:2]])}",
                ])

        # Add task instructions
        prompt_parts.extend([
            "\n=== YOUR TASK ===",
            "Based on the patient symptoms, ML predictions, and similar cases:",
            "1. Provide your assessment of the most likely diagnosis",
            "2. Recommend appropriate prescriptions with dosages",
            "3. Explain your reasoning",
            "4. Mention any warning signs that require immediate care",
            "\nFormat your response clearly with sections for diagnosis, prescriptions, and explanation.",
        ])

        return "\n".join(prompt_parts)

    async def _call_llm(self, enriched_prompt, conversation_history):
        messages = [
            {"role": "system", "content": "You are an expert medical assistant. Provide clear, evidence-based recommendations."}
        ]
        messages.extend(conversation_history)
        messages.append({"role": "user", "content": enriched_prompt})

        response = await client.chat.completions.create(
            model=AZURE_OPENAI_DEPLOYMENT,
            messages=messages,
            max_completion_tokens=10000,
        )
        return response.choices[0].message.content

    def _extract_prescriptions(self, similar_cases):
        if not similar_cases:
            return ["See recommendations below"]

        all_prescriptions = []
        for case, _ in similar_cases[:3]:
            for rx in case.get('prescriptions', []):
                med = rx.get('medication', '')
                if med and med not in all_prescriptions:
                    all_prescriptions.append(med)

        return all_prescriptions[:5] if all_prescriptions else ["See recommendations below"]


hybrid_system = None

async def get_hybrid_recommendation(symptoms, conversation_history=None):
    global hybrid_system
    if hybrid_system is None:
        hybrid_system = HybridMedicalSystem()
    return await hybrid_system.analyze_symptoms(symptoms, conversation_history)


if __name__ == "__main__":
    import asyncio

    async def test():
        test_symptoms = "I have a severe headache with fever for 2 days"
        result = await get_hybrid_recommendation(test_symptoms)
        print(f"Diagnosis: {result['diagnosis']}")
        print(f"Prescriptions: {result['prescriptions']}")

    asyncio.run(test())
