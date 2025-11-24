# Frontend - Prescription Recommendation UI

React frontend with Material-UI providing a chat-style interface for symptom analysis.

## Features

- 💬 Chat-style interface similar to Claude
- 🎨 Material-UI components for clean, modern design
- 📱 Responsive design
- ⚡ Real-time interaction with backend API
- 🔄 Conversation history support

## Setup

1. Install dependencies:
```bash
npm install
```

2. Configure environment (optional):
   - Copy `.env.example` to `.env`
   - Modify `VITE_API_URL` if backend is not on localhost:8000

3. Run development server:
```bash
npm run dev
```

The app will be available at `http://localhost:5173`

## Build for Production

```bash
npm run build
```

## Project Structure

```
src/
├── components/
│   ├── ChatInterface.jsx    # Main chat container
│   ├── Header.jsx            # App header
│   ├── MessageList.jsx       # Message display
│   └── MessageInput.jsx      # Input field
├── services/
│   └── api.js                # API client
├── App.jsx                   # Root component
└── main.jsx                  # Entry point
```

## Usage

1. Start the backend server (see backend/README.md)
2. Start the frontend development server
3. Open your browser to http://localhost:5173
4. Describe your symptoms in the input box
5. View AI-generated diagnosis and prescription recommendations

## Technologies

- **React 18** - UI library
- **Vite** - Build tool and dev server
- **Material-UI v5** - Component library
- **Axios** - HTTP client
- **Emotion** - CSS-in-JS styling
