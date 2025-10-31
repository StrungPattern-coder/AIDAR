/**
 * Dashboard Component
 * Real-time incident monitoring dashboard for officials
 */
import React, { useState, useEffect, useCallback } from 'react';
import { useNavigate } from 'react-router-dom';
import { MapContainer, TileLayer, Marker, Popup, Circle } from 'react-leaflet';
import L from 'leaflet';
import { getIncidents, getIncidentStats, getHotspots, updateIncidentStatus, logout } from '../services/api';
import './Dashboard.css';

// Fix for default marker icons in Leaflet with React
delete L.Icon.Default.prototype._getIconUrl;
L.Icon.Default.mergeOptions({
  iconRetinaUrl: require('leaflet/dist/images/marker-icon-2x.png'),
  iconUrl: require('leaflet/dist/images/marker-icon.png'),
  shadowUrl: require('leaflet/dist/images/marker-shadow.png'),
});

// Custom marker icons based on severity
const getMarkerIcon = (severity) => {
  const colors = {
    High: '#dc3545',
    Medium: '#ffc107',
    Low: '#28a745',
  };

  return L.divIcon({
    className: 'custom-marker',
    html: `<div style="background-color: ${colors[severity] || '#6c757d'}; width: 25px; height: 25px; border-radius: 50%; border: 3px solid white; box-shadow: 0 2px 6px rgba(0,0,0,0.3);"></div>`,
    iconSize: [25, 25],
    iconAnchor: [12, 12],
  });
};

const Dashboard = () => {
  const navigate = useNavigate();
  const [incidents, setIncidents] = useState([]);
  const [filteredIncidents, setFilteredIncidents] = useState([]);
  const [stats, setStats] = useState(null);
  const [hotspots, setHotspots] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [selectedIncident, setSelectedIncident] = useState(null);
  const [user, setUser] = useState(null);

  // Get user from localStorage
  useEffect(() => {
    const userStr = localStorage.getItem('user');
    if (userStr) {
      try {
        setUser(JSON.parse(userStr));
      } catch (e) {
        console.error('Error parsing user data:', e);
      }
    }
  }, []);

  // Logout handler
  const handleLogout = async () => {
    try {
      await logout();
      navigate('/login');
    } catch (error) {
      console.error('Logout error:', error);
      // Still navigate to login even on error
      navigate('/login');
    }
  };

  // Filters
  const [filters, setFilters] = useState({
    status: '',
    category: '',
    severity: '',
  });

  // Map settings with user's current location
  const [mapCenter, setMapCenter] = useState([
    parseFloat(process.env.REACT_APP_MAP_CENTER_LAT) || 40.7580,
    parseFloat(process.env.REACT_APP_MAP_CENTER_LON) || -73.9855,
  ]);
  const mapZoom = parseInt(process.env.REACT_APP_MAP_ZOOM) || 12;

  // Get user's current location for map centering
  useEffect(() => {
    if (navigator.geolocation) {
      navigator.geolocation.getCurrentPosition(
        (position) => {
          setMapCenter([
            position.coords.latitude,
            position.coords.longitude,
          ]);
        },
        (error) => {
          console.warn('Geolocation error:', error.message);
          // Keep default location if geolocation fails or is denied
        }
      );
    }
  }, []);

  // Fetch data
  const fetchData = useCallback(async () => {
    try {
      setLoading(true);
      const [incidentsData, statsData, hotspotsData] = await Promise.all([
        getIncidents({ limit: 200 }),
        getIncidentStats(),
        getHotspots({ status: 'Pending' }),
      ]);

      setIncidents(incidentsData.incidents || []);
      setStats(statsData.stats || null);
      setHotspots(hotspotsData.hotspots || []);
      setError(null);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchData();
    // Auto-refresh every 10 seconds
    const interval = setInterval(fetchData, 10000);
    return () => clearInterval(interval);
  }, [fetchData]);

  // Apply filters
  useEffect(() => {
    let filtered = [...incidents];

    if (filters.status) {
      filtered = filtered.filter((inc) => inc.status === filters.status);
    }
    if (filters.category) {
      filtered = filtered.filter((inc) => inc.category === filters.category);
    }
    if (filters.severity) {
      filtered = filtered.filter((inc) => inc.severity === filters.severity);
    }

    setFilteredIncidents(filtered);
  }, [incidents, filters]);

  const handleStatusUpdate = async (incidentId, newStatus) => {
    try {
      await updateIncidentStatus(incidentId, newStatus);
      // Refresh data
      await fetchData();
      if (selectedIncident && selectedIncident.id === incidentId) {
        setSelectedIncident(null);
      }
    } catch (err) {
      alert(`Failed to update status: ${err.message}`);
    }
  };

  const handleFilterChange = (filterType, value) => {
    setFilters((prev) => ({
      ...prev,
      [filterType]: value,
    }));
  };

  if (loading && incidents.length === 0) {
    return (
      <div className="dashboard-container">
        <div className="loading">Loading dashboard...</div>
      </div>
    );
  }

  return (
    <div className="dashboard-container">
      <header className="dashboard-header">
        <div className="header-left">
          <h1>🚨 AIDAR Dashboard</h1>
          <p>Real-time Emergency Monitoring</p>
        </div>
        <div className="header-right">
          {user && (
            <div className="user-info">
              <div className="user-details">
                <span className="user-name">{user.full_name}</span>
                <span className="user-role">{user.role}</span>
                {user.department && <span className="user-dept">{user.department}</span>}
              </div>
              <button onClick={handleLogout} className="btn-logout">
                <span>🚪</span> Logout
              </button>
            </div>
          )}
        </div>
      </header>

      {error && <div className="error-banner">{error}</div>}

      {/* Statistics */}
      {stats && (
        <div className="stats-grid">
          <div className="stat-card">
            <div className="stat-value">{stats.total}</div>
            <div className="stat-label">Total Incidents</div>
          </div>
          <div className="stat-card pending">
            <div className="stat-value">{stats.by_status.Pending}</div>
            <div className="stat-label">Pending</div>
          </div>
          <div className="stat-card in-progress">
            <div className="stat-value">{stats.by_status['In Progress']}</div>
            <div className="stat-label">In Progress</div>
          </div>
          <div className="stat-card resolved">
            <div className="stat-value">{stats.by_status.Resolved}</div>
            <div className="stat-label">Resolved</div>
          </div>
          <div className="stat-card high-severity">
            <div className="stat-value">{stats.by_severity.High}</div>
            <div className="stat-label">High Severity</div>
          </div>
        </div>
      )}

      {/* Filters */}
      <div className="filters">
        <select value={filters.status} onChange={(e) => handleFilterChange('status', e.target.value)}>
          <option value="">All Statuses</option>
          <option value="Pending">Pending</option>
          <option value="In Progress">In Progress</option>
          <option value="Resolved">Resolved</option>
        </select>

        <select value={filters.category} onChange={(e) => handleFilterChange('category', e.target.value)}>
          <option value="">All Categories</option>
          <option value="Fire">Fire</option>
          <option value="Flood">Flood</option>
          <option value="Medical">Medical</option>
          <option value="Accident">Accident</option>
          <option value="Collapse">Collapse</option>
          <option value="Other">Other</option>
        </select>

        <select value={filters.severity} onChange={(e) => handleFilterChange('severity', e.target.value)}>
          <option value="">All Severities</option>
          <option value="High">High</option>
          <option value="Medium">Medium</option>
          <option value="Low">Low</option>
        </select>

        <button onClick={fetchData} className="btn-refresh">
          🔄 Refresh
        </button>
      </div>

      {/* Map */}
      <div className="map-container">
        <MapContainer 
          key={`${mapCenter[0]}-${mapCenter[1]}`}
          center={mapCenter} 
          zoom={mapZoom} 
          style={{ height: '500px', width: '100%' }}
        >
          <TileLayer
            attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
            url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
          />

          {/* Incident markers */}
          {filteredIncidents.map((incident) => (
            <Marker
              key={incident.id}
              position={[incident.latitude, incident.longitude]}
              icon={getMarkerIcon(incident.severity)}
              eventHandlers={{
                click: () => setSelectedIncident(incident),
              }}
            >
              <Popup>
                <div className="popup-content">
                  <h3>Incident #{incident.id}</h3>
                  <p><strong>Category:</strong> {incident.category}</p>
                  <p><strong>Severity:</strong> <span className={`severity-${incident.severity.toLowerCase()}`}>{incident.severity}</span></p>
                  <p><strong>Status:</strong> {incident.status}</p>
                  <button onClick={() => setSelectedIncident(incident)}>View Details</button>
                </div>
              </Popup>
            </Marker>
          ))}

          {/* Hotspot circles */}
          {hotspots.map((hotspot) => (
            <Circle
              key={`hotspot-${hotspot.cluster_id}`}
              center={[hotspot.center_lat, hotspot.center_lon]}
              radius={500}
              pathOptions={{
                color: hotspot.severity === 'High' ? '#dc3545' : '#ffc107',
                fillColor: hotspot.severity === 'High' ? '#dc3545' : '#ffc107',
                fillOpacity: 0.2,
              }}
            >
              <Popup>
                <div className="popup-content">
                  <h3>Hotspot Alert</h3>
                  <p><strong>Incidents:</strong> {hotspot.incident_count}</p>
                  <p><strong>Category:</strong> {hotspot.dominant_category}</p>
                  <p><strong>Severity:</strong> {hotspot.severity}</p>
                  <p>{hotspot.summary}</p>
                </div>
              </Popup>
            </Circle>
          ))}
        </MapContainer>
      </div>

      {/* Incident List */}
      <div className="incidents-list">
        <h2>Incidents ({filteredIncidents.length})</h2>
        {filteredIncidents.length === 0 ? (
          <p className="no-incidents">No incidents match your filters</p>
        ) : (
          <div className="incident-cards">
            {filteredIncidents.map((incident) => (
              <div
                key={incident.id}
                className={`incident-card ${incident.severity.toLowerCase()}-severity`}
                onClick={() => setSelectedIncident(incident)}
              >
                <div className="incident-header">
                  <span className="incident-id">#{incident.id}</span>
                  <span className={`badge ${incident.status.toLowerCase().replace(' ', '-')}`}>
                    {incident.status}
                  </span>
                </div>
                <h3>{incident.category}</h3>
                <p className="incident-summary">{incident.summary || incident.description.substring(0, 100)}</p>
                <div className="incident-meta">
                  <span className={`severity-badge ${incident.severity.toLowerCase()}`}>
                    {incident.severity}
                  </span>
                  <span className="timestamp">
                    {new Date(incident.timestamp).toLocaleString()}
                  </span>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Incident Detail Modal */}
      {selectedIncident && (
        <div className="modal-overlay" onClick={() => setSelectedIncident(null)}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()}>
            <button className="modal-close" onClick={() => setSelectedIncident(null)}>
              ×
            </button>
            <h2>Incident #{selectedIncident.id}</h2>

            <div className="detail-section">
              <h3>Classification</h3>
              <p><strong>Category:</strong> {selectedIncident.category}</p>
              <p><strong>Severity:</strong> <span className={`severity-${selectedIncident.severity.toLowerCase()}`}>{selectedIncident.severity}</span></p>
              <p><strong>Status:</strong> {selectedIncident.status}</p>
            </div>

            <div className="detail-section">
              <h3>Description</h3>
              <p>{selectedIncident.description}</p>
            </div>

            {selectedIncident.summary && (
              <div className="detail-section">
                <h3>AI Summary</h3>
                <p>{selectedIncident.summary}</p>
              </div>
            )}

            <div className="detail-section">
              <h3>Location</h3>
              <p>Lat: {selectedIncident.latitude.toFixed(6)}, Lon: {selectedIncident.longitude.toFixed(6)}</p>
            </div>

            {selectedIncident.phone && (
              <div className="detail-section">
                <h3>Contact</h3>
                <p>{selectedIncident.phone}</p>
              </div>
            )}

            <div className="detail-section">
              <h3>Timestamps</h3>
              <p><strong>Reported:</strong> {new Date(selectedIncident.timestamp).toLocaleString()}</p>
              {selectedIncident.updated_at && (
                <p><strong>Updated:</strong> {new Date(selectedIncident.updated_at).toLocaleString()}</p>
              )}
            </div>

            <div className="modal-actions">
              {selectedIncident.status === 'Pending' && (
                <button
                  className="btn btn-primary"
                  onClick={() => handleStatusUpdate(selectedIncident.id, 'In Progress')}
                >
                  Mark In Progress
                </button>
              )}
              {selectedIncident.status === 'In Progress' && (
                <button
                  className="btn btn-success"
                  onClick={() => handleStatusUpdate(selectedIncident.id, 'Resolved')}
                >
                  Mark Resolved
                </button>
              )}
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default Dashboard;
