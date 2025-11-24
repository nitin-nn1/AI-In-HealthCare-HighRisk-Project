import { AppBar, Toolbar, Typography, Box } from '@mui/material'
import LocalHospitalIcon from '@mui/icons-material/LocalHospital'

function Header() {
  return (
    <AppBar position="static" elevation={1}>
      <Toolbar>
        <LocalHospitalIcon sx={{ mr: 2 }} />
        <Typography variant="h6" component="div" sx={{ flexGrow: 1 }}>
          Prescription Recommendation System
        </Typography>
        <Typography variant="caption" sx={{ opacity: 0.8 }}>
          Powered by GPT-4.5-mini
        </Typography>
      </Toolbar>
    </AppBar>
  )
}

export default Header
