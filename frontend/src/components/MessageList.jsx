import { Box, Paper, Typography, Chip, CircularProgress, Tooltip } from '@mui/material'
import PersonIcon from '@mui/icons-material/Person'
import SmartToyIcon from '@mui/icons-material/SmartToy'
import WarningIcon from '@mui/icons-material/Warning'
import InfoIcon from '@mui/icons-material/Info'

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

          {/* Display system mode if metadata available */}
          {!isUser && message.metadata && message.metadata.mode && (
            <Box sx={{ mt: 2, mb: 1 }}>
              <Tooltip title={
                message.metadata.mode.includes('HYBRID')
                  ? 'Using ML classifier, RAG retrieval, and LLM'
                  : message.metadata.mode.includes('PARTIAL')
                  ? 'Using some ML/DL features with LLM'
                  : 'ML models not trained yet - using LLM only. Run train_pipeline.py to enable hybrid mode.'
              }>
                <Chip
                  icon={<InfoIcon />}
                  label={message.metadata.mode}
                  size="small"
                  color={message.metadata.mode.includes('HYBRID') ? 'success' : 'warning'}
                  variant={message.metadata.mode.includes('LLM-ONLY') ? 'outlined' : 'filled'}
                  sx={{ fontSize: '0.7rem' }}
                />
              </Tooltip>
            </Box>
          )}

          {/* Display ML predictions if available */}
          {!isUser && message.metadata && message.metadata.ml_predictions && message.metadata.ml_predictions.length > 0 && (
            <Box sx={{ mt: 1, mb: 1 }}>
              <Typography variant="caption" color="text.secondary" sx={{ display: 'block', mb: 0.5 }}>
                ML Predictions:
              </Typography>
              {message.metadata.ml_predictions.map((pred, idx) => (
                <Chip
                  key={idx}
                  label={`${pred.diagnosis} (${pred.confidence})`}
                  size="small"
                  variant="outlined"
                  sx={{ mr: 0.5, mb: 0.5, fontSize: '0.7rem' }}
                />
              ))}
            </Box>
          )}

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
