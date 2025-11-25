"""
Neural Network Classifier for Diagnosis Prediction

Trains a neural network to predict diagnoses from symptom embeddings.

This demonstrates:
- Deep learning for classification
- Multi-class classification
- Model training and evaluation
- Feature engineering with embeddings
"""

import os
import pickle
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
from typing import List, Dict, Tuple
from data.generate_synthetic_data import load_synthetic_data
from models.embedding_model import MedicalEmbeddingModel


class DiagnosisDataset(Dataset):
    """PyTorch Dataset for diagnosis classification."""

    def __init__(self, embeddings: np.ndarray, labels: np.ndarray):
        self.embeddings = torch.FloatTensor(embeddings)
        self.labels = torch.LongTensor(labels)

    def __len__(self):
        return len(self.labels)

    def __getitem__(self, idx):
        return self.embeddings[idx], self.labels[idx]


class DiagnosisClassifier(nn.Module):
    """
    Neural network for diagnosis classification.

    Architecture: Multi-layer perceptron with dropout for regularization.
    """

    def __init__(self, input_dim: int, num_classes: int, hidden_dims: List[int] = [256, 128]):
        super(DiagnosisClassifier, self).__init__()

        layers = []
        prev_dim = input_dim

        # Hidden layers
        for hidden_dim in hidden_dims:
            layers.extend([
                nn.Linear(prev_dim, hidden_dim),
                nn.ReLU(),
                nn.Dropout(0.3),
                nn.BatchNorm1d(hidden_dim)
            ])
            prev_dim = hidden_dim

        # Output layer
        layers.append(nn.Linear(prev_dim, num_classes))

        self.network = nn.Sequential(*layers)

    def forward(self, x):
        return self.network(x)


class DiagnosisPredictor:
    """
    Wrapper for training and using the diagnosis classifier.
    """

    def __init__(self, embedding_model: MedicalEmbeddingModel = None):
        self.embedding_model = embedding_model or MedicalEmbeddingModel()
        self.model = None
        self.label_encoder = LabelEncoder()
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

    def prepare_data(self, cases: List[Dict]) -> Tuple[np.ndarray, np.ndarray, List[str]]:
        """
        Prepare training data from cases.

        Args:
            cases: List of clinical case dictionaries

        Returns:
            embeddings, encoded_labels, original_labels
        """
        print("Preparing training data...")

        # Extract symptoms and diagnoses
        symptoms = [case['symptoms'] for case in cases]
        diagnoses = [case['diagnosis'] for case in cases]

        # Generate embeddings
        print("Generating embeddings...")
        embeddings = self.embedding_model.encode(symptoms, show_progress=True)

        # Encode labels
        encoded_labels = self.label_encoder.fit_transform(diagnoses)

        print(f"✓ Prepared {len(symptoms)} samples with {len(self.label_encoder.classes_)} classes")

        return embeddings, encoded_labels, diagnoses

    def train(
        self,
        cases: List[Dict],
        epochs: int = 50,
        batch_size: int = 32,
        learning_rate: float = 0.001,
        validation_split: float = 0.2
    ):
        """
        Train the diagnosis classifier.

        Args:
            cases: List of clinical cases
            epochs: Number of training epochs
            batch_size: Batch size for training
            learning_rate: Learning rate for optimizer
            validation_split: Fraction of data for validation
        """
        print("\n=== Training Diagnosis Classifier ===\n")

        # Prepare data
        embeddings, labels, _ = self.prepare_data(cases)

        # Train/val split
        # Check if we can stratify (need at least 2 samples per class)
        from collections import Counter
        label_counts = Counter(labels)
        min_samples = min(label_counts.values())

        if min_samples >= 2:
            # Can use stratified split
            X_train, X_val, y_train, y_val = train_test_split(
                embeddings, labels, test_size=validation_split, stratify=labels, random_state=42
            )
        else:
            # Fall back to regular split (no stratification)
            print(f"Warning: Some classes have only {min_samples} sample(s). Using non-stratified split.")
            X_train, X_val, y_train, y_val = train_test_split(
                embeddings, labels, test_size=validation_split, random_state=42
            )

        # Create datasets
        train_dataset = DiagnosisDataset(X_train, y_train)
        val_dataset = DiagnosisDataset(X_val, y_val)

        train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
        val_loader = DataLoader(val_dataset, batch_size=batch_size)

        # Initialize model
        num_classes = len(self.label_encoder.classes_)
        input_dim = embeddings.shape[1]

        self.model = DiagnosisClassifier(input_dim, num_classes).to(self.device)

        # Loss and optimizer
        criterion = nn.CrossEntropyLoss()
        optimizer = optim.Adam(self.model.parameters(), lr=learning_rate)

        # Training loop
        print(f"Training on {len(train_dataset)} samples, validating on {len(val_dataset)} samples")
        print(f"Device: {self.device}\n")

        best_val_acc = 0.0

        for epoch in range(epochs):
            # Training
            self.model.train()
            train_loss = 0.0
            train_correct = 0

            for embeddings_batch, labels_batch in train_loader:
                embeddings_batch = embeddings_batch.to(self.device)
                labels_batch = labels_batch.to(self.device)

                # Forward pass
                outputs = self.model(embeddings_batch)
                loss = criterion(outputs, labels_batch)

                # Backward pass
                optimizer.zero_grad()
                loss.backward()
                optimizer.step()

                train_loss += loss.item()
                _, predicted = torch.max(outputs, 1)
                train_correct += (predicted == labels_batch).sum().item()

            # Validation
            self.model.eval()
            val_loss = 0.0
            val_correct = 0

            with torch.no_grad():
                for embeddings_batch, labels_batch in val_loader:
                    embeddings_batch = embeddings_batch.to(self.device)
                    labels_batch = labels_batch.to(self.device)

                    outputs = self.model(embeddings_batch)
                    loss = criterion(outputs, labels_batch)

                    val_loss += loss.item()
                    _, predicted = torch.max(outputs, 1)
                    val_correct += (predicted == labels_batch).sum().item()

            # Calculate metrics
            train_acc = train_correct / len(train_dataset)
            val_acc = val_correct / len(val_dataset)

            if (epoch + 1) % 10 == 0:
                print(f"Epoch [{epoch+1}/{epochs}] "
                      f"Train Loss: {train_loss/len(train_loader):.4f}, "
                      f"Train Acc: {train_acc:.4f}, "
                      f"Val Loss: {val_loss/len(val_loader):.4f}, "
                      f"Val Acc: {val_acc:.4f}")

            # Save best model
            if val_acc > best_val_acc:
                best_val_acc = val_acc

        print(f"\n✓ Training complete. Best validation accuracy: {best_val_acc:.4f}")

    def predict(self, symptoms: str, top_k: int = 3) -> List[Tuple[str, float]]:
        """
        Predict diagnosis from symptoms.

        Args:
            symptoms: Symptom description
            top_k: Number of top predictions to return

        Returns:
            List of (diagnosis, probability) tuples
        """
        if self.model is None:
            raise ValueError("Model not trained. Call train() first.")

        # Embed symptoms
        embedding = self.embedding_model.encode(symptoms)
        embedding_tensor = torch.FloatTensor(embedding).to(self.device)

        # Predict
        self.model.eval()
        with torch.no_grad():
            outputs = self.model(embedding_tensor)
            probabilities = torch.softmax(outputs, dim=1)[0]

        # Get top-k predictions
        top_probs, top_indices = torch.topk(probabilities, top_k)

        results = []
        for prob, idx in zip(top_probs, top_indices):
            diagnosis = self.label_encoder.classes_[idx.item()]
            results.append((diagnosis, prob.item()))

        return results

    def save(self, directory: str):
        """Save model and label encoder."""
        os.makedirs(directory, exist_ok=True)

        # Save PyTorch model
        model_path = os.path.join(directory, "classifier.pth")
        torch.save(self.model.state_dict(), model_path)

        # Save label encoder
        encoder_path = os.path.join(directory, "label_encoder.pkl")
        with open(encoder_path, 'wb') as f:
            pickle.dump(self.label_encoder, f)

        print(f"✓ Saved model to {directory}")

    def load(self, directory: str):
        """Load model and label encoder."""
        # Load label encoder first to get num_classes
        encoder_path = os.path.join(directory, "label_encoder.pkl")
        with open(encoder_path, 'rb') as f:
            self.label_encoder = pickle.load(f)

        # Initialize model architecture
        num_classes = len(self.label_encoder.classes_)
        input_dim = self.embedding_model.embedding_dim
        self.model = DiagnosisClassifier(input_dim, num_classes).to(self.device)

        # Load weights
        model_path = os.path.join(directory, "classifier.pth")
        self.model.load_state_dict(torch.load(model_path, map_location=self.device))
        self.model.eval()

        print(f"✓ Loaded model from {directory}")


if __name__ == "__main__":
    # Load data
    print("Loading synthetic data...")
    cases = load_synthetic_data()

    # Train classifier
    predictor = DiagnosisPredictor()
    predictor.train(cases, epochs=50)

    # Save model
    predictor.save("trained_models")

    # Test predictions
    print("\n=== Testing Predictions ===\n")
    test_symptoms = [
        "I have a severe headache with fever and body aches",
        "Chest pain and difficulty breathing",
        "Upset stomach with nausea and diarrhea"
    ]

    for symptoms in test_symptoms:
        print(f"\nSymptoms: {symptoms}")
        predictions = predictor.predict(symptoms, top_k=3)
        print("Top predictions:")
        for diagnosis, prob in predictions:
            print(f"  {prob*100:.1f}% - {diagnosis}")
