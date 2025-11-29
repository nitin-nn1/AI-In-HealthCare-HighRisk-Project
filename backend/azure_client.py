# Azure OpenAI client for prescription recommendations

import os
from openai import AsyncAzureOpenAI
from dotenv import load_dotenv
from prompts import create_system_prompt

load_dotenv()

AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")
AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-15-preview")

client = AsyncAzureOpenAI(
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_key=AZURE_OPENAI_API_KEY,
    api_version=AZURE_OPENAI_API_VERSION,
)


async def get_prescription_recommendation(symptoms, conversation_history=None):
    if conversation_history is None:
        conversation_history = []

    messages = [{"role": "system", "content": create_system_prompt()}]
    messages.extend(conversation_history)
    messages.append({"role": "user", "content": symptoms})

    response = await client.chat.completions.create(
        model=AZURE_OPENAI_DEPLOYMENT,
        messages=messages,
        max_completion_tokens=8000,
    )

    assistant_message = response.choices[0].message.content
    return parse_medical_response(assistant_message)


def parse_medical_response(response_text):
    return {
        "diagnosis": "See analysis below",
        "prescriptions": ["See recommendations below"],
        "explanation": response_text,
        "disclaimer": "This is an AI-generated recommendation for educational purposes only. Always consult a licensed healthcare provider."
    }
