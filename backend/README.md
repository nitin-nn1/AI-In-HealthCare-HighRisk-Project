# Backend - Prescription Recommendation API

FastAPI backend that connects to Azure OpenAI GPT-4.5-mini for prescription recommendations.

## Setup

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment variables:
   - Copy `.env.example` to `.env`
   - Fill in your Azure OpenAI credentials

4. Run the server:
```bash
python main.py
```

Or with uvicorn:
```bash
uvicorn main:app --reload --port 8000
```

## API Endpoints

- `GET /` - Root endpoint
- `GET /health` - Health check
- `POST /api/analyze-symptoms` - Analyze symptoms and get prescription recommendations

### Example Request

```json
POST /api/analyze-symptoms
{
  "message": "I have a headache and fever for 2 days",
  "conversation_history": []
}
```

### Example Response

```json
{
  "diagnosis": "Potential viral infection",
  "prescriptions": ["Acetaminophen 500mg", "Rest and hydration"],
  "explanation": "Based on your symptoms...",
  "disclaimer": "This is for educational purposes only..."
}
```

## Project Structure

- `main.py` - FastAPI application and routes
- `azure_client.py` - Azure OpenAI integration
- `prompts.py` - System prompts for the LLM
- `requirements.txt` - Python dependencies
- `.env` - Environment variables (not in git)
