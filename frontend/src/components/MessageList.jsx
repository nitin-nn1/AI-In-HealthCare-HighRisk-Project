import { Box, Paper, Typography, Chip, CircularProgress } from '@mui/material'
import PersonIcon from '@mui/icons-material/Person'
import SmartToyIcon from '@mui/icons-material/SmartToy'
import WarningIcon from '@mui/icons-material/Warning'

function MessageBubble({ message }) {
  const isUser = message.role === 'user'

  return (
    <Box sx={{
      display: 'flex',
      justifyContent: isUser ? 'flex-end' : 'flex-start',
      mb: 2
    }}>
      <Box sx={{
        maxWidth: '80%',
        display: 'flex',
        flexDirection: 'column',
        alignItems: isUser ? 'flex-end' : 'flex-start'
      }}>
        {/* Role indicator */}
        <Box sx={{ display: 'flex', alignItems: 'center', mb: 0.5, gap: 0.5 }}>
          {isUser ? <PersonIcon fontSize="small" /> : <SmartToyIcon fontSize="small" />}
          <Typography variant="caption" color="text.secondary">
            {isUser ? 'You' : 'Medical Assistant'}
          </Typography>
        </Box>

        {/* Message content */}
        <Paper
          elevation={1}
          sx={{
            p: 2,
            bgcolor: isUser ? 'primary.main' : 'background.paper',
            color: isUser ? 'primary.contrastText' : 'text.primary',
            borderRadius: 2,
            border: isUser ? 'none' : '1px solid',
            borderColor: 'divider'
          }}
        >
          <Typography variant="body1" sx={{ whiteSpace: 'pre-wrap' }}>
            {message.content}
          </Typography>

          {/* Display diagnosis and prescriptions if available */}
          {!isUser && message.diagnosis && message.diagnosis !== "See analysis below" && (
            <Box sx={{ mt: 2 }}>
              <Chip
                label={`Diagnosis: ${message.diagnosis}`}
                size="small"
                sx={{ mb: 1 }}
              />
            </Box>
          )}

          {!isUser && message.prescriptions &&
           message.prescriptions.length > 0 &&
           message.prescriptions[0] !== "See recommendations below" && (
            <Box sx={{ mt: 1 }}>
              {message.prescriptions.map((rx, idx) => (
                <Chip
                  key={idx}
                  label={rx}
                  size="small"
                  color="secondary"
                  sx={{ mr: 0.5, mb: 0.5 }}
                />
              ))}
            </Box>
          )}

          {/* Disclaimer */}
          {!isUser && message.disclaimer && (
            <Box sx={{
              mt: 2,
              pt: 2,
              borderTop: '1px solid',
              borderColor: 'divider',
              display: 'flex',
              alignItems: 'flex-start',
              gap: 1
            }}>
              <WarningIcon fontSize="small" color="warning" />
              <Typography variant="caption" color="text.secondary">
                {message.disclaimer}
              </Typography>
            </Box>
          )}
        </Paper>

        {/* Timestamp */}
        <Typography variant="caption" color="text.secondary" sx={{ mt: 0.5 }}>
          {message.timestamp.toLocaleTimeString()}
        </Typography>
      </Box>
    </Box>
  )
}

function MessageList({ messages, isLoading }) {
  return (
    <>
      {messages.map((message, index) => (
        <MessageBubble key={index} message={message} />
      ))}

      {isLoading && (
        <Box sx={{ display: 'flex', justifyContent: 'flex-start', mb: 2 }}>
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 1 }}>
            <CircularProgress size={20} />
            <Typography variant="body2" color="text.secondary">
              Analyzing symptoms...
            </Typography>
          </Box>
        </Box>
      )}
    </>
  )
}

export default MessageList
