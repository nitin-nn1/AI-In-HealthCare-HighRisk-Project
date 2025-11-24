# Setup Guide - Prescription Recommendation System

This guide will walk you through setting up the entire application from scratch.

## Prerequisites

- **Python 3.9+** installed
- **Node.js 16+** and npm installed
- **Azure AI Foundry** account with GPT-4.5-mini deployed
- Terminal/command line access

## Step 1: Get Azure Credentials

1. Log into your Azure AI Foundry portal
2. Navigate to your GPT-4.5-mini deployment
3. Copy the following values:
   - Endpoint URL (e.g., `https://your-resource.openai.azure.com/`)
   - API Key (found in Keys and Endpoint section)
   - Deployment Name (what you named your model deployment)
   - API Version (usually `2024-02-15-preview` or similar)

## Step 2: Backend Setup

### 2.1 Navigate to backend directory

```bash
cd backend
```

### 2.2 Create Python virtual environment

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 2.3 Install Python dependencies

```bash
pip install -r requirements.txt
```

### 2.4 Configure environment variables

Copy the example file:
```bash
cp .env.example .env
```

Edit `.env` file and add your Azure credentials:
```env
AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
AZURE_OPENAI_API_KEY=your-actual-api-key-here
AZURE_OPENAI_DEPLOYMENT=gpt-45-mini
AZURE_OPENAI_API_VERSION=2024-02-15-preview
```

### 2.5 Test the backend

Start the server:
```bash
python main.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

Test by visiting `http://localhost:8000` in your browser - you should see:
```json
{"message": "Prescription Recommendation API is running"}
```

Keep this terminal open and running!

## Step 3: Frontend Setup

Open a **NEW terminal window** (keep backend running).

### 3.1 Navigate to frontend directory

```bash
cd frontend
```

### 3.2 Install Node.js dependencies

```bash
npm install
```

This will take a few minutes to download all dependencies.

### 3.3 Start the development server

```bash
npm run dev
```

You should see:
```
  VITE v5.2.0  ready in XXX ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
```

## Step 4: Test the Application

1. Open your browser to `http://localhost:5173`
2. You should see the Prescription Recommendation System interface
3. Try entering a test symptom: "I have a headache and fever"
4. You should receive a response from the AI

## Troubleshooting

### Backend Issues

**Error: Module not found**
```bash
pip install -r requirements.txt
```

**Error: Azure OpenAI authentication failed**
- Double-check your API key in `backend/.env`
- Ensure endpoint URL ends with `/`
- Verify deployment name matches Azure

**Error: Port 8000 already in use**
```bash
# Find and kill the process using port 8000
# On Linux/Mac:
lsof -ti:8000 | xargs kill -9

# On Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

### Frontend Issues

**Error: npm install fails**
```bash
# Clear npm cache and retry
npm cache clean --force
rm -rf node_modules package-lock.json
npm install
```

**Error: Cannot connect to backend**
- Ensure backend is running on port 8000
- Check browser console for CORS errors
- Verify `VITE_API_URL` in frontend/.env (if you created one)

**Error: Port 5173 already in use**
```bash
# Vite will automatically try port 5174, 5175, etc.
# Or kill the process:
lsof -ti:5173 | xargs kill -9
```

## Architecture Overview

```
User Browser (localhost:5173)
       ↓
   React Frontend
       ↓
   HTTP Request
       ↓
FastAPI Backend (localhost:8000)
       ↓
   Azure OpenAI SDK
       ↓
Azure AI Foundry (GPT-4.5-mini)
```

## Next Steps

1. **Customize prompts**: Edit `backend/prompts.py` to refine AI behavior
2. **Enhance UI**: Modify React components in `frontend/src/components/`
3. **Add features**:
   - Medical history collection
   - Drug interaction checking
   - Symptom severity assessment
4. **Testing**: Create test cases with known symptom-diagnosis pairs
5. **Evaluation**: Compare AI recommendations against medical guidelines

## Development Workflow

### Making changes to backend:
1. Edit Python files
2. Server will auto-reload (if using `--reload` flag)
3. Test changes at `http://localhost:8000`

### Making changes to frontend:
1. Edit React components
2. Vite will hot-reload automatically
3. See changes immediately in browser

## Production Deployment

For production deployment, you'll need to:

1. **Backend**: Deploy to Azure App Service, AWS, or similar
2. **Frontend**: Build and deploy to Vercel, Netlify, or Azure Static Web Apps
3. **Security**:
   - Move API keys to Azure Key Vault
   - Add rate limiting
   - Implement user authentication
   - Add input validation and sanitization

## Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [Material-UI Documentation](https://mui.com/)
- [Azure OpenAI Documentation](https://learn.microsoft.com/en-us/azure/ai-services/openai/)

## Support

If you encounter issues:
1. Check the console output for error messages
2. Review this troubleshooting guide
3. Verify all environment variables are set correctly
4. Ensure both servers are running simultaneously
