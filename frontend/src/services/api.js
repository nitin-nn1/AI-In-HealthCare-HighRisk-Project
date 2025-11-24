import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

export const analyzeSymptoms = async (message, conversationHistory = []) => {
  try {
    const response = await api.post('/api/analyze-symptoms', {
      message,
      conversation_history: conversationHistory,
    })
    return response.data
  } catch (error) {
    if (error.response) {
      // Server responded with error
      throw new Error(error.response.data.detail || 'Server error occurred')
    } else if (error.request) {
      // No response received
      throw new Error('Cannot connect to server. Make sure the backend is running.')
    } else {
      // Other error
      throw new Error('An unexpected error occurred')
    }
  }
}

export default api
