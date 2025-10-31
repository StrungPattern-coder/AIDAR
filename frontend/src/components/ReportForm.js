/**
 * ReportForm Component
 * Allows citizens to report emergencies without login
 */
import React, { useState, useEffect } from 'react';
import { submitReport } from '../services/api';
import './ReportForm.css';

const ReportForm = () => {
  const [formData, setFormData] = useState({
    description: '',
    phone: '',
    latitude: null,
    longitude: null,
    image: null,
  });

  const [loading, setLoading] = useState(false);
  const [submitted, setSubmitted] = useState(false);
  const [error, setError] = useState(null);
  const [locationStatus, setLocationStatus] = useState('');
  const [result, setResult] = useState(null);

  // Get user's location on component mount
  useEffect(() => {
    if (navigator.geolocation) {
      setLocationStatus('Getting location...');
      navigator.geolocation.getCurrentPosition(
        (position) => {
          setFormData((prev) => ({
            ...prev,
            latitude: position.coords.latitude,
            longitude: position.coords.longitude,
          }));
          setLocationStatus('Location captured ✓');
          console.log('Location captured:', position.coords.latitude, position.coords.longitude);
        },
        (error) => {
          console.error('Error getting location:', error);
          let errorMessage = 'Location unavailable - ';
          switch(error.code) {
            case error.PERMISSION_DENIED:
              errorMessage += 'Please allow location access';
              break;
            case error.POSITION_UNAVAILABLE:
              errorMessage += 'Location information unavailable';
              break;
            case error.TIMEOUT:
              errorMessage += 'Location request timed out';
              break;
            default:
              errorMessage += 'Unknown error';
          }
          setLocationStatus(errorMessage + ' ⚠️');
          // Do NOT set default location - let user know they need to enable it
          setFormData((prev) => ({
            ...prev,
            latitude: null,
            longitude: null,
          }));
        },
        {
          enableHighAccuracy: true,
          timeout: 10000,
          maximumAge: 0
        }
      );
    } else {
      setLocationStatus('Geolocation not supported by browser ⚠️');
      setFormData((prev) => ({
        ...prev,
        latitude: null,
        longitude: null,
      }));
    }
  }, []);

  // Function to retry getting location
  const retryLocation = () => {
    if (navigator.geolocation) {
      setLocationStatus('Getting location...');
      navigator.geolocation.getCurrentPosition(
        (position) => {
          setFormData((prev) => ({
            ...prev,
            latitude: position.coords.latitude,
            longitude: position.coords.longitude,
          }));
          setLocationStatus('Location captured ✓');
          console.log('Location captured:', position.coords.latitude, position.coords.longitude);
        },
        (error) => {
          console.error('Error getting location:', error);
          let errorMessage = 'Location unavailable - ';
          switch(error.code) {
            case error.PERMISSION_DENIED:
              errorMessage += 'Please allow location access';
              break;
            case error.POSITION_UNAVAILABLE:
              errorMessage += 'Location information unavailable';
              break;
            case error.TIMEOUT:
              errorMessage += 'Location request timed out';
              break;
            default:
              errorMessage += 'Unknown error';
          }
          setLocationStatus(errorMessage + ' ⚠️');
        },
        {
          enableHighAccuracy: true,
          timeout: 10000,
          maximumAge: 0
        }
      );
    }
  };

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
  };

  const handleImageChange = (e) => {
    const file = e.target.files[0];
    if (file) {
      // Convert to base64
      const reader = new FileReader();
      reader.onloadend = () => {
        setFormData((prev) => ({
          ...prev,
          image: reader.result,
        }));
      };
      reader.readAsDataURL(file);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);

    try {
      // Validate required fields
      if (!formData.description.trim()) {
        throw new Error('Please describe the emergency');
      }

      if (!formData.latitude || !formData.longitude) {
        throw new Error('Location is required');
      }

      // Submit report
      const response = await submitReport({
        description: formData.description,
        phone: formData.phone || null,
        latitude: formData.latitude,
        longitude: formData.longitude,
        image: formData.image,
      });

      console.log('Report submitted:', response);
      setResult(response.incident);
      setSubmitted(true);

      // Reset form
      setFormData({
        description: '',
        phone: '',
        latitude: formData.latitude,
        longitude: formData.longitude,
        image: null,
      });
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleNewReport = () => {
    setSubmitted(false);
    setResult(null);
    setError(null);
  };

  if (submitted) {
    return (
      <div className="report-form-container">
        <div className="success-message">
          <div className="success-icon">✓</div>
          <h2>Report Submitted Successfully!</h2>
          <p>Your report has been received and is being processed.</p>

          {result && (
            <div className="report-summary">
              <h3>Report Details:</h3>
              <div className="detail-row">
                <span className="label">Report ID:</span>
                <span className="value">#{result.id}</span>
              </div>
              <div className="detail-row">
                <span className="label">Category:</span>
                <span className={`value category-${result.category.toLowerCase()}`}>
                  {result.category}
                </span>
              </div>
              <div className="detail-row">
                <span className="label">Severity:</span>
                <span className={`value severity-${result.severity.toLowerCase()}`}>
                  {result.severity}
                </span>
              </div>
              <div className="detail-row">
                <span className="label">Status:</span>
                <span className="value">{result.status}</span>
              </div>
              {result.summary && (
                <div className="detail-row">
                  <span className="label">Summary:</span>
                  <span className="value">{result.summary}</span>
                </div>
              )}
            </div>
          )}

          <button onClick={handleNewReport} className="btn btn-primary">
            Report Another Emergency
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="report-form-container">
      <div className="header">
        <h1>🚨 Report Emergency</h1>
        <p>No login required • Response within minutes</p>
      </div>

      <form onSubmit={handleSubmit} className="report-form">
        <div className="form-group">
          <label htmlFor="description">
            Describe the Emergency <span className="required">*</span>
          </label>
          <textarea
            id="description"
            name="description"
            value={formData.description}
            onChange={handleChange}
            placeholder="Please provide details about what happened, where, and if anyone needs help..."
            rows="6"
            required
            disabled={loading}
          />
        </div>

        <div className="form-group">
          <label htmlFor="phone">
            Contact Number <span className="optional">(optional)</span>
          </label>
          <input
            type="tel"
            id="phone"
            name="phone"
            value={formData.phone}
            onChange={handleChange}
            placeholder="+1234567890"
            disabled={loading}
          />
        </div>

        <div className="form-group">
          <label htmlFor="image">
            Upload Photo/Video <span className="optional">(optional)</span>
          </label>
          <input
            type="file"
            id="image"
            accept="image/*,video/*"
            onChange={handleImageChange}
            disabled={loading}
          />
          {formData.image && <span className="file-status">✓ File selected</span>}
        </div>

        <div className="location-status">
          <span className="location-icon">📍</span>
          <span>{locationStatus}</span>
          {formData.latitude && formData.longitude ? (
            <span className="coordinates">
              ({formData.latitude.toFixed(6)}, {formData.longitude.toFixed(6)})
            </span>
          ) : (
            <button 
              type="button" 
              onClick={retryLocation} 
              className="btn-retry-location"
              disabled={loading}
            >
              Retry Location
            </button>
          )}
        </div>

        {error && <div className="error-message">{error}</div>}

        <button type="submit" className="btn btn-submit" disabled={loading}>
          {loading ? 'Submitting...' : 'Submit Report'}
        </button>

        <p className="disclaimer">
          Your report will be sent to local authorities immediately. 
          For life-threatening emergencies, please also call 911.
        </p>
      </form>
    </div>
  );
};

export default ReportForm;
