# Load and merge Kaggle datasets for training

import os
import json
import pandas as pd

DATA_DIR = os.path.dirname(__file__)

SYMPTOMS_FILE = "Disease_symptom_and_patient_profile_dataset.csv"
DRUGS_FILE = "drug_prescriptions_to_disease.csv"


def load_symptoms_dataset():
    path = os.path.join(DATA_DIR, SYMPTOMS_FILE)
    return pd.read_csv(path)


def load_drugs_dataset():
    path = os.path.join(DATA_DIR, DRUGS_FILE)
    df = pd.read_csv(path)
    # drop unnamed index column if present
    if df.columns[0].startswith('Unnamed'):
        df = df.drop(df.columns[0], axis=1)
    return df


def build_drug_lookup(drugs_df):
    """Build a lookup dict from disease -> list of drugs"""
    lookup = {}
    for _, row in drugs_df.iterrows():
        disease = row['disease'].lower().strip()
        drug = row['drug']
        if disease not in lookup:
            lookup[disease] = []
        if drug not in lookup[disease]:
            lookup[disease].append(drug)
    return lookup


def find_drugs_for_disease(disease_name, drug_lookup):
    """Find drugs for a disease, trying exact then partial match"""
    disease_lower = disease_name.lower().strip()

    # exact match
    if disease_lower in drug_lookup:
        return drug_lookup[disease_lower]

    # partial match - disease name contained in drug dataset disease
    for drug_disease, drugs in drug_lookup.items():
        if disease_lower in drug_disease or drug_disease in disease_lower:
            return drugs

    return None


def format_symptoms_text(row):
    """Convert row to natural language symptom description"""
    parts = []

    # symptoms
    if row['Fever'] == 'Yes':
        parts.append("fever")
    if row['Cough'] == 'Yes':
        parts.append("cough")
    if row['Fatigue'] == 'Yes':
        parts.append("fatigue")
    if row['Difficulty Breathing'] == 'Yes':
        parts.append("difficulty breathing")

    # patient info
    age = row['Age']
    gender = row['Gender'].lower()
    parts.append(f"{age} year old {gender}")

    # health indicators
    bp = row['Blood Pressure']
    if bp != 'Normal':
        parts.append(f"{bp.lower()} blood pressure")

    chol = row['Cholesterol Level']
    if chol != 'Normal':
        parts.append(f"{chol.lower()} cholesterol")

    if not parts[:4]:  # no symptoms listed
        parts.insert(0, "general discomfort")

    return "Patient presents with " + ", ".join(parts) + "."


def create_training_cases():
    """Create training cases by merging symptom and drug datasets"""
    print("Loading datasets...")
    symptoms_df = load_symptoms_dataset()
    drugs_df = load_drugs_dataset()

    print(f"Symptoms dataset: {len(symptoms_df)} rows, {symptoms_df['Disease'].nunique()} diseases")
    print(f"Drugs dataset: {len(drugs_df)} rows, {drugs_df['disease'].nunique()} diseases")

    drug_lookup = build_drug_lookup(drugs_df)

    cases = []
    matched = 0
    unmatched_diseases = set()

    for idx, row in symptoms_df.iterrows():
        disease = row['Disease']
        drugs = find_drugs_for_disease(disease, drug_lookup)

        if drugs is None:
            unmatched_diseases.add(disease)
            continue

        matched += 1

        # build case
        case = {
            "case_id": idx,
            "symptoms": format_symptoms_text(row),
            "diagnosis": disease,
            "prescriptions": [{"medication": d, "dosage": "as directed", "duration": "as needed"} for d in drugs[:3]],
            "patient_profile": {
                "age": int(row['Age']),
                "gender": row['Gender'],
                "blood_pressure": row['Blood Pressure'],
                "cholesterol": row['Cholesterol Level']
            },
            "outcome": row['Outcome Variable']
        }
        cases.append(case)

    print(f"Created {len(cases)} training cases")
    print(f"Matched: {matched}, Unmatched diseases: {len(unmatched_diseases)}")
    if unmatched_diseases:
        print(f"Unmatched: {list(unmatched_diseases)[:5]}...")

    return cases


def save_training_data(output_file="clinical_cases.json"):
    """Create and save training data"""
    cases = create_training_cases()

    output_path = os.path.join(DATA_DIR, output_file)
    with open(output_path, 'w') as f:
        json.dump(cases, f, indent=2)

    print(f"Saved to {output_path}")
    return cases


def load_training_data(filename="clinical_cases.json"):
    """Load saved training data"""
    filepath = os.path.join(DATA_DIR, filename)
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Not found: {filepath}. Run save_training_data() first.")

    with open(filepath, 'r') as f:
        return json.load(f)


if __name__ == "__main__":
    cases = save_training_data()

    # show sample
    print("\nSample case:")
    import json
    print(json.dumps(cases[0], indent=2))
