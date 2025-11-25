"""
Hybrid Inference System

Combines multiple ML/DL techniques with LLM:
1. RAG - Retrieve similar cases from vector database
2. Classification - Predict diagnosis with neural network
3. LLM - Generate final recommendation with enriched context

This demonstrates ensemble approach and multi-model integration.
"""

import os
from typing import List, Dict, Tuple
from models.embedding_model import MedicalEmbeddingModel
from models.vector_db import MedicalVectorDB
from models.classifier import DiagnosisPredictor
from azure_client import client, AZURE_OPENAI_DEPLOYMENT


class HybridMedicalSystem:
    """
    Hybrid system combining RAG, ML classifier, and LLM.
    """

    def __init__(
        self,
        vector_db_path: str = "vector_db",
        classifier_path: str = "trained_models"
    ):
        """
        Initialize the hybrid system.

        Args:
            vector_db_path: Path to saved vector database
            classifier_path: Path to saved classifier model
        """
        import logging

        # Set up logging
        self.logger = logging.getLogger("HybridMedicalSystem")
        self.logger.setLevel(logging.INFO)

        # Create console handler if not already exists
        if not self.logger.handlers:
            handler = logging.StreamHandler()
            handler.setLevel(logging.INFO)
            formatter = logging.Formatter('[%(name)s] %(levelname)s: %(message)s')
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)

        self.logger.info("Initializing Hybrid Medical System...")

        # Initialize flags
        self.rag_enabled = False
        self.classifier_enabled = False
        self.embedding_model = None
        self.vector_db = None
        self.classifier = None

        # Try to initialize embedding model
        try:
            self.embedding_model = MedicalEmbeddingModel()
            self.logger.info("✓ Embedding model loaded")
        except Exception as e:
            self.logger.warning(f"Could not load embedding model: {e}")
            self.logger.warning("System will operate in LLM-only mode")
            return

        # Load vector database for RAG
        self.logger.info("Attempting to load vector database...")
        self.vector_db = MedicalVectorDB(self.embedding_model)
        try:
            self.vector_db.load(vector_db_path)
            self.rag_enabled = True
            self.logger.info("✓ Vector database loaded - RAG enabled")
        except Exception as e:
            self.logger.warning(f"Could not load vector DB: {e}")
            self.logger.warning("⚠️  RAG is DISABLED - System will not retrieve similar cases")
            self.rag_enabled = False

        # Load classifier
        self.logger.info("Attempting to load diagnosis classifier...")
        self.classifier = DiagnosisPredictor(self.embedding_model)
        try:
            self.classifier.load(classifier_path)
            self.classifier_enabled = True
            self.logger.info("✓ Neural network classifier loaded - ML predictions enabled")
        except Exception as e:
            self.logger.warning(f"Could not load classifier: {e}")
            self.logger.warning("⚠️  ML Classifier is DISABLED - System will not provide confidence scores")
            self.classifier_enabled = False

        # Log final system state
        if self.rag_enabled and self.classifier_enabled:
            self.logger.info("✓ Hybrid system FULLY OPERATIONAL (RAG + ML + LLM)")
        elif self.rag_enabled or self.classifier_enabled:
            modes = []
            if self.rag_enabled:
                modes.append("RAG")
            if self.classifier_enabled:
                modes.append("ML")
            modes.append("LLM")
            self.logger.info(f"✓ Hybrid system PARTIALLY OPERATIONAL ({' + '.join(modes)})")
        else:
            self.logger.warning("⚠️  System running in LLM-ONLY mode")
            self.logger.warning("⚠️  To enable full hybrid features, run: python train_pipeline.py")

    async def analyze_symptoms(
        self,
        symptoms: str,
        conversation_history: List[Dict] = None,
        use_rag: bool = True,
        use_classifier: bool = True
    ) -> Dict:
        """
        Analyze symptoms using hybrid approach.

        Args:
            symptoms: Patient symptom description
            conversation_history: Previous conversation messages
            use_rag: Whether to use RAG retrieval
            use_classifier: Whether to use ML classifier

        Returns:
            Dictionary with diagnosis, prescriptions, explanation, and metadata
        """
        if conversation_history is None:
            conversation_history = []

        # Step 1: RAG - Retrieve similar cases
        similar_cases = []
        if use_rag and self.rag_enabled:
            self.logger.info("Step 1: Retrieving similar cases (RAG)...")
            results = self.vector_db.search(symptoms, k=5)
            similar_cases = results
        elif use_rag:
            self.logger.warning("RAG requested but not available - skipping retrieval")

        # Step 2: ML Classification - Predict diagnosis
        ml_predictions = []
        if use_classifier and self.classifier_enabled:
            self.logger.info("Step 2: Predicting diagnosis (ML Classifier)...")
            ml_predictions = self.classifier.predict(symptoms, top_k=3)
        elif use_classifier:
            self.logger.warning("ML classifier requested but not available - skipping prediction")

        # Step 3: Build enriched context for LLM
        enriched_prompt = self._build_enriched_prompt(
            symptoms,
            similar_cases,
            ml_predictions
        )

        # Step 4: LLM generates final recommendation
        if similar_cases or ml_predictions:
            self.logger.info("Step 3: Generating recommendation (LLM with enriched context)...")
        else:
            self.logger.warning("Step 3: Generating recommendation (LLM-only mode - no ML/RAG data available)...")

        llm_response = await self._call_llm(enriched_prompt, conversation_history)

        # Step 5: Package results
        result = {
            "diagnosis": ml_predictions[0][0] if ml_predictions else "See analysis below",
            "prescriptions": self._extract_prescriptions(similar_cases),
            "explanation": llm_response,
            "disclaimer": "⚠️ This is an AI-generated recommendation for educational purposes only. Always consult a licensed healthcare provider before taking any medication.",
            "metadata": {
                "ml_predictions": [
                    {"diagnosis": diag, "confidence": f"{prob*100:.1f}%"}
                    for diag, prob in ml_predictions
                ],
                "similar_cases_count": len(similar_cases),
                "rag_enabled": self.rag_enabled,
                "classifier_enabled": self.classifier_enabled,
                "mode": self._get_system_mode(),
            }
        }

        # Log completion
        self.logger.info(f"✓ Analysis complete (mode: {result['metadata']['mode']})")

        return result

    def _get_system_mode(self) -> str:
        """Get current system operating mode."""
        if self.rag_enabled and self.classifier_enabled:
            return "HYBRID (RAG + ML + LLM)"
        elif self.rag_enabled:
            return "PARTIAL (RAG + LLM)"
        elif self.classifier_enabled:
            return "PARTIAL (ML + LLM)"
        else:
            return "LLM-ONLY (Models not trained)"

    def _build_enriched_prompt(
        self,
        symptoms: str,
        similar_cases: List[Tuple[Dict, float]],
        ml_predictions: List[Tuple[str, float]]
    ) -> str:
        """
        Build enriched prompt combining RAG results and ML predictions.
        """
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

    async def _call_llm(self, enriched_prompt: str, conversation_history: List[Dict]) -> str:
        """
        Call LLM with enriched prompt.
        """
        messages = [
            {"role": "system", "content": "You are an expert medical assistant. Provide clear, evidence-based recommendations."}
        ]

        # Add conversation history
        messages.extend(conversation_history)

        # Add enriched prompt
        messages.append({"role": "user", "content": enriched_prompt})

        try:
            response = await client.chat.completions.create(
                model=AZURE_OPENAI_DEPLOYMENT,
                messages=messages,
                max_completion_tokens=10000,
            )

            return response.choices[0].message.content

        except Exception as e:
            raise Exception(f"LLM API error: {str(e)}")

    def _extract_prescriptions(self, similar_cases: List[Tuple[Dict, float]]) -> List[str]:
        """
        Extract common prescriptions from similar cases.
        """
        if not similar_cases:
            return ["See recommendations below"]

        # Get prescriptions from top 3 similar cases
        all_prescriptions = []
        for case, _ in similar_cases[:3]:
            for rx in case.get('prescriptions', []):
                med = rx.get('medication', '')
                if med and med not in all_prescriptions:
                    all_prescriptions.append(med)

        return all_prescriptions[:5] if all_prescriptions else ["See recommendations below"]


# Global instance (will be initialized when models are ready)
hybrid_system = None


async def get_hybrid_recommendation(
    symptoms: str,
    conversation_history: List[Dict] = None
) -> dict:
    """
    Main entry point for hybrid inference.

    Args:
        symptoms: Patient symptom description
        conversation_history: Previous conversation

    Returns:
        Recommendation dictionary
    """
    global hybrid_system

    # Initialize on first call
    if hybrid_system is None:
        hybrid_system = HybridMedicalSystem()

    return await hybrid_system.analyze_symptoms(symptoms, conversation_history)


if __name__ == "__main__":
    import asyncio

    async def test_hybrid_system():
        """Test the hybrid system."""
        print("\n=== Testing Hybrid Medical System ===\n")

        test_symptoms = "I have a severe headache with fever for 2 days and body aches"

        result = await get_hybrid_recommendation(test_symptoms)

        print("\n=== RESULTS ===\n")
        print(f"Diagnosis: {result['diagnosis']}")
        print(f"\nPrescriptions: {', '.join(result['prescriptions'])}")
        print(f"\nML Predictions:")
        for pred in result['metadata']['ml_predictions']:
            print(f"  - {pred['diagnosis']}: {pred['confidence']}")
        print(f"\nSimilar cases found: {result['metadata']['similar_cases_count']}")
        print(f"\nExplanation:\n{result['explanation']}")

    asyncio.run(test_hybrid_system())
