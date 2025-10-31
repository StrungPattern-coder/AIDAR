/**
 * API Service
 * Handles all API calls to the backend
 */

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:5001/api';

/**
 * Get authentication token from localStorage
 */
const getAuthToken = () => {
  return localStorage.getItem('token');
};

/**
 * Get auth headers for protected endpoints
 */
const getAuthHeaders = () => {
  const token = getAuthToken();
  return {
    'Content-Type': 'application/json',
    ...(token && { 'Authorization': `Bearer ${token}` })
  };
};

// ============================================================================
// AUTHENTICATION APIs
// ============================================================================

/**
 * Login user
 */
export const login = async (username, password) => {
  try {
    const response = await fetch(`${API_URL}/auth/login`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ username, password }),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || 'Login failed');
    }

    return data;
  } catch (error) {
    console.error('Login error:', error);
    throw error;
  }
};

/**
 * Verify current token
 */
export const verifyToken = async () => {
  try {
    const response = await fetch(`${API_URL}/auth/verify`, {
      headers: getAuthHeaders(),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || 'Token verification failed');
    }

    return data;
  } catch (error) {
    console.error('Token verification error:', error);
    throw error;
  }
};

/**
 * Logout user
 */
export const logout = async () => {
  try {
    const response = await fetch(`${API_URL}/auth/logout`, {
      method: 'POST',
      headers: getAuthHeaders(),
    });

    // Clear local storage regardless of response
    localStorage.removeItem('token');
    localStorage.removeItem('user');

    if (!response.ok) {
      const data = await response.json();
      throw new Error(data.error || 'Logout failed');
    }

    return { message: 'Logged out successfully' };
  } catch (error) {
    // Still clear local storage on error
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    console.error('Logout error:', error);
    throw error;
  }
};

/**
 * Get current user info
 */
export const getCurrentUser = async () => {
  try {
    const response = await fetch(`${API_URL}/auth/me`, {
      headers: getAuthHeaders(),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || 'Failed to fetch user info');
    }

    return data;
  } catch (error) {
    console.error('Error fetching user info:', error);
    throw error;
  }
};

/**
 * Change password
 */
export const changePassword = async (currentPassword, newPassword) => {
  try {
    const response = await fetch(`${API_URL}/auth/change-password`, {
      method: 'POST',
      headers: getAuthHeaders(),
      body: JSON.stringify({ current_password: currentPassword, new_password: newPassword }),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || 'Failed to change password');
    }

    return data;
  } catch (error) {
    console.error('Error changing password:', error);
    throw error;
  }
};

// ============================================================================
// INCIDENT REPORTING APIs (Public - No Auth Required)
// ============================================================================

/**
 * Submit an incident report
 */
export const submitReport = async (reportData) => {
  try {
    const response = await fetch(`${API_URL}/report`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(reportData),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || 'Failed to submit report');
    }

    return data;
  } catch (error) {
    console.error('Error submitting report:', error);
    throw error;
  }
};

/**
 * Get all incidents with optional filters (Protected - Requires Auth)
 */
export const getIncidents = async (filters = {}) => {
  try {
    const queryParams = new URLSearchParams(filters).toString();
    const url = `${API_URL}/incidents${queryParams ? '?' + queryParams : ''}`;

    const response = await fetch(url, {
      headers: getAuthHeaders(),
    });
    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || 'Failed to fetch incidents');
    }

    return data;
  } catch (error) {
    console.error('Error fetching incidents:', error);
    throw error;
  }
};

/**
 * Update incident status (Protected - Requires Auth)
 */
export const updateIncidentStatus = async (incidentId, status) => {
  try {
    const response = await fetch(`${API_URL}/incidents/${incidentId}`, {
      method: 'PATCH',
      headers: getAuthHeaders(),
      body: JSON.stringify({ status }),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || 'Failed to update status');
    }

    return data;
  } catch (error) {
    console.error('Error updating status:', error);
    throw error;
  }
};

/**
 * Get incident statistics (Protected - Requires Auth)
 */
export const getIncidentStats = async () => {
  try {
    const response = await fetch(`${API_URL}/incidents/stats`, {
      headers: getAuthHeaders(),
    });
    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || 'Failed to fetch stats');
    }

    return data;
  } catch (error) {
    console.error('Error fetching stats:', error);
    throw error;
  }
};

/**
 * Get hotspots (Protected - Requires Auth)
 */
export const getHotspots = async (params = {}) => {
  try {
    const queryParams = new URLSearchParams(params).toString();
    const url = `${API_URL}/hotspots${queryParams ? '?' + queryParams : ''}`;

    const response = await fetch(url, {
      headers: getAuthHeaders(),
    });
    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || 'Failed to fetch hotspots');
    }

    return data;
  } catch (error) {
    console.error('Error fetching hotspots:', error);
    throw error;
  }
};

/**
 * Get single incident
 */
export const getIncident = async (incidentId) => {
  try {
    const response = await fetch(`${API_URL}/report/${incidentId}`);
    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || 'Failed to fetch incident');
    }

    return data;
  } catch (error) {
    console.error('Error fetching incident:', error);
    throw error;
  }
};
