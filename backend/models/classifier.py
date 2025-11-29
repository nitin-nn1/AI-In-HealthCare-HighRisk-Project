# Neural network classifier for diagnosis prediction

import os
import pickle
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from collections import Counter
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
from data.generate_synthetic_data import load_synthetic_data
from models.embedding_model import MedicalEmbeddingModel


class DiagnosisDataset(Dataset):
    def __init__(self, embeddings, labels):
        self.embeddings = torch.FloatTensor(embeddings)
        self.labels = torch.LongTensor(labels)

    def __len__(self):
        return len(self.labels)

    def __getitem__(self, idx):
        return self.embeddings[idx], self.labels[idx]


class DiagnosisClassifier(nn.Module):
    def __init__(self, input_dim, num_classes, hidden_dims=[256, 128]):
        super(DiagnosisClassifier, self).__init__()

        layers = []
        prev_dim = input_dim

        for hidden_dim in hidden_dims:
            layers.extend([
                nn.Linear(prev_dim, hidden_dim),
                nn.ReLU(),
                nn.Dropout(0.3),
                nn.BatchNorm1d(hidden_dim)
            ])
            prev_dim = hidden_dim

        layers.append(nn.Linear(prev_dim, num_classes))
        self.network = nn.Sequential(*layers)

    def forward(self, x):
        return self.network(x)


class DiagnosisPredictor:
    def __init__(self, embedding_model=None):
        self.embedding_model = embedding_model or MedicalEmbeddingModel()
        self.model = None
        self.label_encoder = LabelEncoder()
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

    def prepare_data(self, cases):
        print("Preparing training data...")
        symptoms = [case['symptoms'] for case in cases]
        diagnoses = [case['diagnosis'] for case in cases]

        print("Generating embeddings...")
        embeddings = self.embedding_model.encode(symptoms, show_progress=True)
        encoded_labels = self.label_encoder.fit_transform(diagnoses)

        print(f"Prepared {len(symptoms)} samples with {len(self.label_encoder.classes_)} classes")
        return embeddings, encoded_labels, diagnoses

    def train(self, cases, epochs=50, batch_size=32, learning_rate=0.001, validation_split=0.2):
        print("\nTraining classifier...")

        embeddings, labels, _ = self.prepare_data(cases)

        # check if stratified split is possible
        label_counts = Counter(labels)
        min_samples = min(label_counts.values())

        if min_samples >= 2:
            X_train, X_val, y_train, y_val = train_test_split(
                embeddings, labels, test_size=validation_split, stratify=labels, random_state=42
            )
        else:
            print(f"Warning: Some classes have only {min_samples} sample(s), using non-stratified split")
            X_train, X_val, y_train, y_val = train_test_split(
                embeddings, labels, test_size=validation_split, random_state=42
            )

        train_dataset = DiagnosisDataset(X_train, y_train)
        val_dataset = DiagnosisDataset(X_val, y_val)
        train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
        val_loader = DataLoader(val_dataset, batch_size=batch_size)

        num_classes = len(self.label_encoder.classes_)
        input_dim = embeddings.shape[1]
        self.model = DiagnosisClassifier(input_dim, num_classes).to(self.device)

        criterion = nn.CrossEntropyLoss()
        optimizer = optim.Adam(self.model.parameters(), lr=learning_rate)

        print(f"Training on {len(train_dataset)} samples, validating on {len(val_dataset)}")
        best_val_acc = 0.0

        for epoch in range(epochs):
            self.model.train()
            train_loss = 0.0
            train_correct = 0

            for emb_batch, lbl_batch in train_loader:
                emb_batch = emb_batch.to(self.device)
                lbl_batch = lbl_batch.to(self.device)

                outputs = self.model(emb_batch)
                loss = criterion(outputs, lbl_batch)

                optimizer.zero_grad()
                loss.backward()
                optimizer.step()

                train_loss += loss.item()
                _, predicted = torch.max(outputs, 1)
                train_correct += (predicted == lbl_batch).sum().item()

            # validation
            self.model.eval()
            val_correct = 0
            with torch.no_grad():
                for emb_batch, lbl_batch in val_loader:
                    emb_batch = emb_batch.to(self.device)
                    lbl_batch = lbl_batch.to(self.device)
                    outputs = self.model(emb_batch)
                    _, predicted = torch.max(outputs, 1)
                    val_correct += (predicted == lbl_batch).sum().item()

            train_acc = train_correct / len(train_dataset)
            val_acc = val_correct / len(val_dataset)

            if (epoch + 1) % 10 == 0:
                print(f"Epoch {epoch+1}/{epochs} - Train Acc: {train_acc:.4f}, Val Acc: {val_acc:.4f}")

            if val_acc > best_val_acc:
                best_val_acc = val_acc

        print(f"Training complete. Best val accuracy: {best_val_acc:.4f}")

    def predict(self, symptoms, top_k=3):
        if self.model is None:
            raise ValueError("Model not trained")

        embedding = self.embedding_model.encode(symptoms)
        embedding_tensor = torch.FloatTensor(embedding).to(self.device)

        self.model.eval()
        with torch.no_grad():
            outputs = self.model(embedding_tensor)
            probs = torch.softmax(outputs, dim=1)[0]

        top_probs, top_indices = torch.topk(probs, top_k)

        results = []
        for prob, idx in zip(top_probs, top_indices):
            diagnosis = self.label_encoder.classes_[idx.item()]
            results.append((diagnosis, prob.item()))
        return results

    def save(self, directory):
        os.makedirs(directory, exist_ok=True)
        torch.save(self.model.state_dict(), os.path.join(directory, "classifier.pth"))
        with open(os.path.join(directory, "label_encoder.pkl"), 'wb') as f:
            pickle.dump(self.label_encoder, f)
        print(f"Saved model to {directory}")

    def load(self, directory):
        with open(os.path.join(directory, "label_encoder.pkl"), 'rb') as f:
            self.label_encoder = pickle.load(f)

        num_classes = len(self.label_encoder.classes_)
        input_dim = self.embedding_model.embedding_dim
        self.model = DiagnosisClassifier(input_dim, num_classes).to(self.device)
        self.model.load_state_dict(torch.load(os.path.join(directory, "classifier.pth"), map_location=self.device))
        self.model.eval()
        print(f"Loaded model from {directory}")


if __name__ == "__main__":
    print("Loading data...")
    cases = load_synthetic_data()

    predictor = DiagnosisPredictor()
    predictor.train(cases, epochs=50)
    predictor.save("trained_models")

    # test
    print("\nTesting predictions:")
    test_symptoms = ["headache and fever", "chest pain", "stomach pain and nausea"]
    for s in test_symptoms:
        preds = predictor.predict(s, top_k=3)
        print(f"\n{s}:")
        for diag, prob in preds:
            print(f"  {prob*100:.1f}% - {diag}")
