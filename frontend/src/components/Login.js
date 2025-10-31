/**
 * Login Component
 * Authentication page for government/emergency officials
 */
import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { login as loginApi } from '../services/api';
import './Login.css';

const Login = ({ onLogin }) => {
  const [formData, setFormData] = useState({
    username: '',
    password: '',
  });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const navigate = useNavigate();

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
    // Clear error when user types
    if (error) setError(null);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);

    try {
      // Validate fields
      if (!formData.username.trim() || !formData.password) {
        throw new Error('Please enter both username and password');
      }

      // Call login API
      const response = await loginApi(formData.username, formData.password);

      // Store token and user data
      localStorage.setItem('token', response.token);
      localStorage.setItem('user', JSON.stringify(response.user));

      console.log('Login successful:', response.user);

      // Call parent callback
      if (onLogin) {
        onLogin(response.user);
      }

      // Redirect to dashboard
      navigate('/dashboard');
    } catch (err) {
      console.error('Login error:', err);
      setError(err.message || 'Login failed. Please check your credentials.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="login-container">
      <div className="login-box">
        <div className="login-header">
          <div className="logo">
            <span className="logo-icon">🚨</span>
            <h1>AIDAR</h1>
          </div>
          <p className="subtitle">Emergency Officials Portal</p>
        </div>

        <form onSubmit={handleSubmit} className="login-form">
          <div className="form-group">
            <label htmlFor="username">
              <span className="label-icon">👤</span>
              Username
            </label>
            <input
              type="text"
              id="username"
              name="username"
              value={formData.username}
              onChange={handleChange}
              placeholder="Enter your username"
              disabled={loading}
              autoComplete="username"
              autoFocus
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="password">
              <span className="label-icon">🔒</span>
              Password
            </label>
            <input
              type="password"
              id="password"
              name="password"
              value={formData.password}
              onChange={handleChange}
              placeholder="Enter your password"
              disabled={loading}
              autoComplete="current-password"
              required
            />
          </div>

          {error && (
            <div className="error-message">
              <span className="error-icon">⚠️</span>
              {error}
            </div>
          )}

          <button type="submit" className="btn-login" disabled={loading}>
            {loading ? (
              <>
                <span className="spinner"></span>
                Logging in...
              </>
            ) : (
              <>
                <span className="btn-icon">🔓</span>
                Sign In
              </>
            )}
          </button>
        </form>

        <div className="login-footer">
          <p className="info-text">
            <span className="info-icon">ℹ️</span>
            For official emergency personnel only
          </p>
          <p className="contact-text">
            Need access? Contact system administrator
          </p>
        </div>

        <div className="demo-credentials">
          <details>
            <summary>Demo Credentials</summary>
            <div className="demo-info">
              <p><strong>Admin:</strong> admin / admin123</p>
              <p><strong>Fire Dept:</strong> fire_dept / fire123</p>
              <p><strong>Police:</strong> police_dept / police123</p>
              <p><strong>EMS:</strong> medical_ems / ems123</p>
            </div>
          </details>
        </div>
      </div>

      <div className="background-pattern"></div>
    </div>
  );
};

export default Login;
