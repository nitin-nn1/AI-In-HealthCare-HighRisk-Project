import { useState, useRef, useEffect } from 'react'
import { Box, Paper, Alert } from '@mui/material'
import MessageList from './MessageList'
import MessageInput from './MessageInput'
import { analyzeSymptoms } from '../services/api'

function ChatInterface() {
  const [messages, setMessages] = useState([
    {
      role: 'assistant',
      content: 'Hello! I\'m your medical assistant. Please describe your symptoms, and I\'ll help analyze them and provide potential diagnoses with prescription recommendations.\n\n⚠️ **Important**: This is for educational purposes only and not a substitute for professional medical advice.',
      timestamp: new Date(),
    }
  ])
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState(null)
  const messagesEndRef = useRef(null)

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  const handleSendMessage = async (messageText) => {
    if (!messageText.trim() || isLoading) return

    // Add user message
    const userMessage = {
      role: 'user',
      content: messageText,
      timestamp: new Date(),
    }

    setMessages(prev => [...prev, userMessage])
    setIsLoading(true)
    setError(null)

    try {
      // Prepare conversation history for API
      const conversationHistory = messages.map(msg => ({
        role: msg.role,
        content: msg.content
      }))

      // Call API
      const response = await analyzeSymptoms(messageText, conversationHistory)

      // Add assistant response
      const assistantMessage = {
        role: 'assistant',
        content: response.explanation,
        diagnosis: response.diagnosis,
        prescriptions: response.prescriptions,
        disclaimer: response.disclaimer,
        metadata: response.metadata || {},
        timestamp: new Date(),
      }

      setMessages(prev => [...prev, assistantMessage])
    } catch (err) {
      setError(err.message || 'Failed to get response from the server')
      console.error('Error:', err)
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <Box sx={{
      display: 'flex',
      flexDirection: 'column',
      height: '100%',
      bgcolor: 'background.paper',
      borderRadius: 2,
      overflow: 'hidden',
      boxShadow: 1
    }}>
      {/* Messages Area */}
      <Box sx={{
        flex: 1,
        overflow: 'auto',
        p: 2,
        display: 'flex',
        flexDirection: 'column'
      }}>
        <MessageList messages={messages} isLoading={isLoading} />
        <div ref={messagesEndRef} />
      </Box>

      {/* Error Display */}
      {error && (
        <Box sx={{ px: 2, pb: 1 }}>
          <Alert severity="error" onClose={() => setError(null)}>
            {error}
          </Alert>
        </Box>
      )}

      {/* Input Area */}
      <Paper elevation={3} sx={{ p: 2, borderRadius: 0 }}>
        <MessageInput
          onSend={handleSendMessage}
          disabled={isLoading}
        />
      </Paper>
    </Box>
  )
}

export default ChatInterface
