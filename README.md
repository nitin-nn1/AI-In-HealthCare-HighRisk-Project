# Prescription Recommendation System

AI-powered medical assistant that analyzes symptoms and provides diagnosis with prescription recommendations using Azure OpenAI GPT-4.5-mini.

## Overview

The goal of this assignment is for you to take on a high-risk project that you always wanted to try but were afraid to fail. Here you can fail in your aim and still achieve a high score on your assignment. Grading will be based on your level of effort, not how great your results were. For this reason, we encourage you not to choose something that will be an easy task for you. Even if you will fail miserably in the end and produce no result or bad results, as long you have tried hard, you can still get a high score on this assignment.

## Learning Outcomes

- Design a project related to AI in healthcare.
- Use various technologies and methods to create an approach to solving a healthcare question.
- Write an ACM-style research report.
- Present the findings of your project in a recorded presentation.

## Team Name

The Vital Duo

## Team Members

- Nitin Nagavel
- Jason Smith

## Topic

Prescription Recommendation LLM Based on Diagnosis

## Objectives

- Build an LLM to recommend accurate prescriptions from user inputs (take symptoms and recommend a prescription)
- Use clinical notes to identify symptoms in (weighted clinical notes) to train model.
- Identify the diagnosis
- Provide prescription(s) based on diagnosis

## Output

- Create a website that will prompt the use to provide symptoms they are experiencing
- Analyze the symptoms and generate one or more diagnosis with a list of prescriptions
- Ensure alignment with real-world medical guidelines
- Evaluate safety, accuracy, and explainability

---

## Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **Azure OpenAI** - GPT-4.5-mini model
- **Python 3.9+** - Programming language

### Frontend
- **React 18** - UI framework
- **Material-UI v5** - Component library
- **Vite** - Build tool and dev server
- **Axios** - HTTP client

## Project Structure

```
aihealth-highrisk/
├── backend/              # FastAPI backend
│   ├── main.py          # API routes and app configuration
│   ├── azure_client.py  # Azure OpenAI integration
│   ├── prompts.py       # LLM system prompts
│   ├── requirements.txt # Python dependencies
│   ├── .env.example     # Example environment variables
│   └── README.md        # Backend documentation
├── frontend/            # React frontend
│   ├── src/
│   │   ├── components/  # React components
│   │   ├── services/    # API client
│   │   ├── App.jsx      # Root component
│   │   └── main.jsx     # Entry point
│   ├── package.json     # Node dependencies
│   ├── vite.config.js   # Vite configuration
│   └── README.md        # Frontend documentation
└── README.md            # This file
```

## Quick Start

### 1. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure Azure credentials
cp .env.example .env
# Edit .env with your Azure OpenAI credentials

# Run the server
python main.py
```

Backend will be available at `http://localhost:8000`

### 2. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

Frontend will be available at `http://localhost:5173`

## Azure AI Foundry Configuration

You need to set up the following in your `backend/.env` file:

```env
AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
AZURE_OPENAI_API_KEY=your-api-key-here
AZURE_OPENAI_DEPLOYMENT=gpt-45-mini
AZURE_OPENAI_API_VERSION=2024-02-15-preview
```

Get these values from your Azure AI Foundry deployment.

## Features

- 💬 **Chat Interface** - Conversational UI similar to Claude
- 🏥 **Symptom Analysis** - AI-powered symptom interpretation
- 💊 **Prescription Recommendations** - Evidence-based medication suggestions
- 📋 **Diagnosis Generation** - Potential diagnoses based on symptoms
- ⚠️ **Safety Disclaimers** - Clear warnings about educational purpose
- 📱 **Responsive Design** - Works on desktop and mobile
- 🔄 **Conversation History** - Maintains context across messages

## Usage

1. Start both backend and frontend servers
2. Open your browser to `http://localhost:5173`
3. Type your symptoms in the chat input
4. Receive AI-generated analysis, diagnosis, and prescription recommendations
5. Continue the conversation to provide more details or ask questions

## Safety & Disclaimers

⚠️ **Important**: This system is for educational purposes only and is not a substitute for professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare provider before making any medical decisions.

## Development

### API Endpoints

- `GET /` - Root endpoint
- `GET /health` - Health check
- `POST /api/analyze-symptoms` - Analyze symptoms and get recommendations

### Adding New Features

- **Backend**: Modify `prompts.py` to adjust LLM behavior
- **Frontend**: Add new components in `src/components/`
- **Styling**: Customize theme in `src/main.jsx`

## License

Educational project for AI in Healthcare course.

## Contributors

- Nitin Nagavel
- Jason Smith