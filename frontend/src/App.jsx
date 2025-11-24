import { useState } from 'react'
import { Box, Container } from '@mui/material'
import ChatInterface from './components/ChatInterface'
import Header from './components/Header'

function App() {
  return (
    <Box sx={{
      display: 'flex',
      flexDirection: 'column',
      height: '100vh',
      bgcolor: 'background.default'
    }}>
      <Header />
      <Container
        maxWidth="md"
        sx={{
          flex: 1,
          display: 'flex',
          flexDirection: 'column',
          py: 2,
          overflow: 'hidden'
        }}
      >
        <ChatInterface />
      </Container>
    </Box>
  )
}

export default App
