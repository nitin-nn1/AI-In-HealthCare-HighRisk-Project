from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import os
from dotenv import load_dotenv

from azure_client import get_prescription_recommendation

# Load environment variables
load_dotenv()

app = FastAPI(title="Prescription Recommendation API")

# Configure CORS for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # Vite and CRA default ports
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class SymptomRequest(BaseModel):
    message: str
    conversation_history: Optional[List[dict]] = []


class DiagnosisResponse(BaseModel):
    diagnosis: str
    prescriptions: List[str]
    explanation: str
    disclaimer: str


@app.get("/")
async def root():
    return {"message": "Prescription Recommendation API is running"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


@app.post("/api/analyze-symptoms", response_model=DiagnosisResponse)
async def analyze_symptoms(request: SymptomRequest):
    """
    Analyze patient symptoms and provide diagnosis with prescription recommendations.
    """
    try:
        if not request.message.strip():
            raise HTTPException(status_code=400, detail="Symptoms cannot be empty")

        # Call Azure OpenAI GPT-4.5-mini
        result = await get_prescription_recommendation(
            symptoms=request.message,
            conversation_history=request.conversation_history
        )

        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing request: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
