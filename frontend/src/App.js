import React, { useState } from 'react';
import ReportForm from './components/ReportForm';
import Dashboard from './components/Dashboard';
import './App.css';

function App() {
  const [view, setView] = useState('report'); // 'report' or 'dashboard'

  return (
    <div className="App">
      <nav className="nav-bar">
        <div className="nav-brand">AIDAR</div>
        <div className="nav-links">
          <button
            className={view === 'report' ? 'active' : ''}
            onClick={() => setView('report')}
          >
            Report Emergency
          </button>
          <button
            className={view === 'dashboard' ? 'active' : ''}
            onClick={() => setView('dashboard')}
          >
            Dashboard
          </button>
        </div>
      </nav>

      <main className="main-content">
        {view === 'report' && <ReportForm />}
        {view === 'dashboard' && <Dashboard />}
      </main>

      <footer className="footer">
        <p>&copy; 2024 AIDAR - AI-Powered Instant Disaster Assistance & Response</p>
        <p>For life-threatening emergencies, please call 911</p>
      </footer>
    </div>
  );
}

export default App;
