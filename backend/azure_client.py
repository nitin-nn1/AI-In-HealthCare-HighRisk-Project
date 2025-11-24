import os
from typing import List, Dict
from openai import AsyncAzureOpenAI
from dotenv import load_dotenv

from prompts import create_system_prompt, format_conversation_history

load_dotenv()

# Azure OpenAI Configuration
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
AZURE_OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")
AZURE_OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-15-preview")

# Initialize Azure OpenAI client
client = AsyncAzureOpenAI(
    azure_endpoint=AZURE_OPENAI_ENDPOINT,
    api_key=AZURE_OPENAI_API_KEY,
    api_version=AZURE_OPENAI_API_VERSION,
)


async def get_prescription_recommendation(
    symptoms: str,
    conversation_history: List[Dict] = None
) -> dict:
    """
    Get prescription recommendations from Azure OpenAI GPT-4.5-mini.

    Args:
        symptoms: User's symptom description
        conversation_history: Previous messages in the conversation

    Returns:
        dict with diagnosis, prescriptions, explanation, and disclaimer
    """
    if conversation_history is None:
        conversation_history = []

    # Build messages for the API
    messages = [
        {"role": "system", "content": create_system_prompt()}
    ]

    # Add conversation history
    messages.extend(conversation_history)

    # Add current user message
    messages.append({"role": "user", "content": symptoms})

    try:
        # Debug: Print what we're sending
        print(f"DEBUG - Sending to Azure:")
        print(f"  Model: {AZURE_OPENAI_DEPLOYMENT}")
        print(f"  Messages count: {len(messages)}")
        print(f"  Last message: {messages[-1]}")

        # Call Azure OpenAI
        # Note: GPT-o1-mini (gpt-5-mini) uses reasoning tokens before generating output
        # Need higher token limit to account for reasoning + output
        response = await client.chat.completions.create(
            model=AZURE_OPENAI_DEPLOYMENT,
            messages=messages,
            max_completion_tokens=8000,  # Increased for reasoning models
        )

        # Debug: Print full response
        print(f"DEBUG - Full response object: {response}")
        print(f"DEBUG - Number of choices: {len(response.choices)}")

        # Extract response
        assistant_message = response.choices[0].message.content

        # Debug logging
        print(f"DEBUG - Response from Azure: '{assistant_message}'")
        print(f"DEBUG - Response type: {type(assistant_message)}")
        print(f"DEBUG - Response length: {len(assistant_message) if assistant_message else 0}")
        print(f"DEBUG - Finish reason: {response.choices[0].finish_reason}")

        # Parse the response
        result = parse_medical_response(assistant_message)
        print(f"DEBUG - Parsed result: {result}")

        return result

    except Exception as e:
        raise Exception(f"Azure OpenAI API error: {str(e)}")


def parse_medical_response(response_text: str) -> dict:
    """
    Parse the LLM response into structured format.

    For now, returns the response as explanation.
    You can enhance this to extract structured data.
    """
    return {
        "diagnosis": "See analysis below",
        "prescriptions": ["See recommendations below"],
        "explanation": response_text,
        "disclaimer": "⚠️ This is an AI-generated recommendation for educational purposes only. Always consult a licensed healthcare provider before taking any medication."
    }
