import React from 'react'
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom'
import Dashboard from './pages/Dashboard'
import Institutions from './pages/Institutions'
import Certificates from './pages/Certificates'
import VerifyCertificate from './pages/VerifyCertificate'
import Recipients from './pages/Recipients'

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        {/* Navigation */}
        <nav className="bg-blue-700 text-white shadow-lg">
          <div className="container mx-auto px-4 py-4 flex justify-between items-center">
            <Link to="/" className="text-2xl font-bold flex items-center gap-2">
              🎓 Certificate Hub
            </Link>
            <div className="flex gap-6">
              <Link to="/" className="hover:text-blue-200">Dashboard</Link>
              <Link to="/verify" className="hover:text-blue-200">Verify</Link>
              <Link to="/institutions" className="hover:text-blue-200">Institutions</Link>
              <Link to="/certificates" className="hover:text-blue-200">Certificates</Link>
              <Link to="/recipients" className="hover:text-blue-200">Recipients</Link>
            </div>
          </div>
        </nav>

        {/* Main Content */}
        <main className="container mx-auto px-4 py-8">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/verify" element={<VerifyCertificate />} />
            <Route path="/institutions" element={<Institutions />} />
            <Route path="/certificates" element={<Certificates />} />
            <Route path="/recipients" element={<Recipients />} />
          </Routes>
        </main>

        {/* Footer */}
        <footer className="bg-gray-800 text-white py-6 mt-12">
          <div className="container mx-auto px-4 text-center">
            <p>© 2024 Digital Certificate Verification System. All rights reserved.</p>
          </div>
        </footer>
      </div>
    </Router>
  )
}

export default App
