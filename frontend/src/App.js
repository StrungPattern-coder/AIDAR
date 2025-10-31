import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate, Link } from 'react-router-dom';
import ReportForm from './components/ReportForm';
import Dashboard from './components/Dashboard';
import Login from './components/Login';
import ProtectedRoute from './components/ProtectedRoute';
import './App.css';

function App() {
  const handleLogin = () => {
    // Handle login success (token is managed in localStorage)
    window.location.href = '/dashboard';
  };

  return (
    <Router>
      <div className="App">
        <Routes>
          {/* Public route - Citizen emergency reporting */}
          <Route path="/" element={
            <>
              <nav className="nav-bar">
                <div className="nav-brand">🚨 AIDAR</div>
                <div className="nav-links">
                  <Link to="/" className="nav-link">
                    Report Emergency
                  </Link>
                  <Link to="/login" className="nav-link official-login">
                    Official Login →
                  </Link>
                </div>
              </nav>

              <main className="main-content">
                <ReportForm />
              </main>

              <footer className="footer">
                <p>&copy; 2025 AIDAR - AI-Powered Instant Disaster Assistance & Response</p>
                <p>For life-threatening emergencies, please call 011-1078</p>
              </footer>
            </>
          } />

          {/* Login route - Government officials */}
          <Route path="/login" element={<Login onLogin={handleLogin} />} />

          {/* Protected route - Dashboard for authenticated officials */}
          <Route path="/dashboard" element={
            <ProtectedRoute>
              <Dashboard />
            </ProtectedRoute>
          } />

          {/* Redirect any unknown routes to home */}
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
