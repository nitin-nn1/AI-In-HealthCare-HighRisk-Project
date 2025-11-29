from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from dotenv import load_dotenv

from azure_client import get_prescription_recommendation
from hybrid_inference import get_hybrid_recommendation

load_dotenv()

app = FastAPI(title="Prescription Recommendation API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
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
    metadata: Optional[dict] = None


@app.get("/")
async def root():
    return {"message": "API is running"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


@app.post("/api/analyze-symptoms", response_model=DiagnosisResponse)
async def analyze_symptoms(request: SymptomRequest):
    try:
        if not request.message.strip():
            raise HTTPException(status_code=400, detail="Symptoms cannot be empty")

        result = await get_hybrid_recommendation(
            symptoms=request.message,
            conversation_history=request.conversation_history
        )
        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/analyze-symptoms-simple", response_model=DiagnosisResponse)
async def analyze_symptoms_simple(request: SymptomRequest):
    try:
        if not request.message.strip():
            raise HTTPException(status_code=400, detail="Symptoms cannot be empty")

        result = await get_prescription_recommendation(
            symptoms=request.message,
            conversation_history=request.conversation_history
        )
        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
