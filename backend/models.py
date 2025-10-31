"""
Database models for AIDAR system.
Defines the Incident model and related database schema.
"""
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Incident(db.Model):
    """
    Incident model representing an emergency report.
    
    Attributes:
        id: Primary key
        description: Citizen's report text
        category: AI-classified type (Fire, Flood, Medical, Accident, Collapse, Other)
        severity: AI-determined severity (High, Medium, Low)
        summary: AI-generated summary
        latitude: GPS latitude coordinate
        longitude: GPS longitude coordinate
        image_url: Path to uploaded image/video (optional)
        phone: Contact phone number (optional)
        status: Current status (Pending, In Progress, Resolved)
        cluster_id: ID of incident cluster for hotspot detection
        timestamp: When the report was created
        updated_at: When the report was last updated
    """
    
    __tablename__ = 'incidents'
    
    # Primary key
    id = db.Column(db.Integer, primary_key=True)
    
    # Report content
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50), nullable=False, default='Other')
    severity = db.Column(db.String(20), nullable=False, default='Medium')
    summary = db.Column(db.Text, nullable=True)
    
    # Location data
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)
    
    # Optional media and contact
    image_url = db.Column(db.String(255), nullable=True)
    phone = db.Column(db.String(20), nullable=True)
    
    # Status tracking
    status = db.Column(db.String(20), nullable=False, default='Pending')
    cluster_id = db.Column(db.Integer, nullable=True)
    
    # Timestamps
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        """String representation of Incident."""
        return f'<Incident {self.id}: {self.category} - {self.severity}>'
    
    def to_dict(self):
        """
        Convert incident to dictionary for JSON serialization.
        
        Returns:
            dict: Dictionary representation of the incident
        """
        return {
            'id': self.id,
            'description': self.description,
            'category': self.category,
            'severity': self.severity,
            'summary': self.summary,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'image_url': self.image_url,
            'phone': self.phone,
            'status': self.status,
            'cluster_id': self.cluster_id,
            'timestamp': self.timestamp.isoformat() if self.timestamp else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    @staticmethod
    def get_valid_categories():
        """Return list of valid incident categories."""
        return ['Fire', 'Flood', 'Medical', 'Accident', 'Collapse', 'Other']
    
    @staticmethod
    def get_valid_severities():
        """Return list of valid severity levels."""
        return ['High', 'Medium', 'Low']
    
    @staticmethod
    def get_valid_statuses():
        """Return list of valid status values."""
        return ['Pending', 'In Progress', 'Resolved']


class IncidentCluster(db.Model):
    """
    Model representing a cluster of nearby incidents (hotspot).
    
    Attributes:
        id: Primary key
        center_lat: Center latitude of the cluster
        center_lon: Center longitude of the cluster
        incident_count: Number of incidents in this cluster
        severity: Highest severity in the cluster
        summary: Combined summary of cluster incidents
        timestamp: When the cluster was created
    """
    
    __tablename__ = 'incident_clusters'
    
    id = db.Column(db.Integer, primary_key=True)
    center_lat = db.Column(db.Float, nullable=False)
    center_lon = db.Column(db.Float, nullable=False)
    incident_count = db.Column(db.Integer, default=0)
    severity = db.Column(db.String(20), nullable=False)
    summary = db.Column(db.Text, nullable=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        """Convert cluster to dictionary for JSON serialization."""
        return {
            'id': self.id,
            'center_lat': self.center_lat,
            'center_lon': self.center_lon,
            'incident_count': self.incident_count,
            'severity': self.severity,
            'summary': self.summary,
            'timestamp': self.timestamp.isoformat() if self.timestamp else None
        }
