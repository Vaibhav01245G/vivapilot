import { useState } from 'react'
import { Routes, Route, useNavigate } from 'react-router-dom'
import LandingPage from './pages/LandingPage'
import StudentLogin from './pages/StudentLogin'
import Workspace from './pages/Workspace'
import VivaRoom from './pages/VivaRoom'
import AdminPage from './pages/AdminPage'

export default function App() {
  const [sessionData, setSessionData] = useState(null)
  const navigate = useNavigate()

  return (
    <div className="min-h-screen relative overflow-hidden">
      {/* Background Glows */}
      <div className="glow-effect top-[-100px] left-[-100px]"></div>
      <div className="glow-effect bottom-[-100px] right-[-100px] bg-accent/20"></div>

      <div className="relative z-10">
        <Routes>
          {/* 1. Landing Page */}
          <Route path="/" element={<LandingPage onStart={() => navigate('/student-login')} />} />
          
          {/* 2. Admin Portal */}
          <Route path="/admin" element={<AdminPage />} />
          
          {/* 3. Student Login */}
          <Route path="/student-login" element={<StudentLogin setSessionData={setSessionData} onNext={() => navigate('/workspace')} />} />
          
          {/* 4. Workspace (Code Editor) */}
          <Route path="/workspace" element={<Workspace sessionData={sessionData} setSessionData={setSessionData} onNext={() => navigate('/viva')} />} />
          
          {/* 5. Live Viva Room */}
          <Route path="/viva" element={<VivaRoom sessionData={sessionData} onHome={() => navigate('/')} />} />
        </Routes>
      </div>
    </div>
  )
}