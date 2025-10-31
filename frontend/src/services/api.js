/**
 * API Service
 * Handles all API calls to the backend
 */

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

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
 * Get all incidents with optional filters
 */
export const getIncidents = async (filters = {}) => {
  try {
    const queryParams = new URLSearchParams(filters).toString();
    const url = `${API_URL}/incidents${queryParams ? '?' + queryParams : ''}`;

    const response = await fetch(url);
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
 * Update incident status
 */
export const updateIncidentStatus = async (incidentId, status) => {
  try {
    const response = await fetch(`${API_URL}/incidents/${incidentId}`, {
      method: 'PATCH',
      headers: {
        'Content-Type': 'application/json',
      },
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
 * Get incident statistics
 */
export const getIncidentStats = async () => {
  try {
    const response = await fetch(`${API_URL}/incidents/stats`);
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
 * Get hotspots
 */
export const getHotspots = async (params = {}) => {
  try {
    const queryParams = new URLSearchParams(params).toString();
    const url = `${API_URL}/hotspots${queryParams ? '?' + queryParams : ''}`;

    const response = await fetch(url);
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
