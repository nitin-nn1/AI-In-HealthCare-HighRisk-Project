# Generate synthetic clinical data using LLM

import json
import asyncio
import os
from openai import AsyncAzureOpenAI
from dotenv import load_dotenv
from tqdm import tqdm

load_dotenv()

client = AsyncAzureOpenAI(
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-15-preview"),
)

DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")

CONDITION_CATEGORIES = [
    "respiratory infections",
    "gastrointestinal issues",
    "musculoskeletal pain",
    "dermatological conditions",
    "cardiovascular symptoms",
    "neurological symptoms",
    "endocrine disorders",
    "allergic reactions",
    "mental health conditions",
    "urinary tract issues",
]


async def generate_clinical_case(category, case_num, variation=1):
    prompt = f"""Generate a clinical case for: {category}

Variation #{variation}. Return JSON:
{{
    "case_id": {case_num},
    "category": "{category}",
    "symptoms": "patient symptoms (2-4 sentences)",
    "duration": "how long",
    "severity": "mild/moderate/severe",
    "diagnosis": "diagnosis",
    "differential_diagnoses": ["alt1", "alt2"],
    "prescriptions": [
        {{"medication": "name", "dosage": "dose", "duration": "length"}}
    ],
    "clinical_reasoning": "reasoning",
    "red_flags": "warning signs"
}}

Use common diagnoses for {category}. Be realistic."""

    try:
        response = await client.chat.completions.create(
            model=DEPLOYMENT,
            messages=[{"role": "user", "content": prompt}],
            max_completion_tokens=10000,
        )

        content = response.choices[0].message.content

        # clean up json
        if "```json" in content:
            content = content.split("```json")[1].split("```")[0].strip()
        elif "```" in content:
            content = content.split("```")[1].split("```")[0].strip()

        return json.loads(content)

    except Exception as e:
        print(f"Error case {case_num}: {e}")
        return None


async def generate_dataset(num_cases=100, output_file="synthetic_clinical_notes.json"):
    print(f"Generating {num_cases} cases...")

    cases = []
    case_num = 1
    cases_per_cat = max(5, num_cases // len(CONDITION_CATEGORIES))

    for category in CONDITION_CATEGORIES:
        print(f"\n{category}")

        for i in tqdm(range(cases_per_cat)):
            variation = (i % 5) + 1
            case = await generate_clinical_case(category, case_num, variation)
            if case:
                cases.append(case)
                case_num += 1
            await asyncio.sleep(0.5)

        if len(cases) >= num_cases:
            break

    output_path = os.path.join(os.path.dirname(__file__), output_file)
    with open(output_path, 'w') as f:
        json.dump(cases, f, indent=2)

    print(f"\nGenerated {len(cases)} cases -> {output_path}")
    return cases


def load_synthetic_data(filename="synthetic_clinical_notes.json"):
    filepath = os.path.join(os.path.dirname(__file__), filename)
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Not found: {filepath}")

    with open(filepath, 'r') as f:
        return json.load(f)


if __name__ == "__main__":
    asyncio.run(generate_dataset(num_cases=50))
