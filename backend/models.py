"""
Database models for AIDAR system.
Defines the Incident model and related database schema.
"""
from datetime import datetime, timedelta
from flask_sqlalchemy import SQLAlchemy
import bcrypt
import jwt
import os

db = SQLAlchemy()


class User(db.Model):
    """
    User model for government/emergency officials.
    """
    
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    full_name = db.Column(db.String(120), nullable=False)
    department = db.Column(db.String(100), nullable=True)
    role = db.Column(db.String(20), nullable=False, default='operator')
    is_active = db.Column(db.Boolean, default=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    last_login = db.Column(db.DateTime, nullable=True)
    
    def __repr__(self):
        return f'<User {self.username} - {self.role}>'
    
    def set_password(self, password):
        self.password_hash = bcrypt.hashpw(
            password.encode('utf-8'),
            bcrypt.gensalt()
        ).decode('utf-8')
    
    def check_password(self, password):
        return bcrypt.checkpw(
            password.encode('utf-8'),
            self.password_hash.encode('utf-8')
        )
    
    def generate_token(self, expires_in=86400):
        payload = {
            'user_id': self.id,
            'username': self.username,
            'role': self.role,
            'exp': datetime.utcnow() + timedelta(seconds=expires_in)
        }
        secret_key = os.environ.get('JWT_SECRET_KEY', 'dev-secret-key-change-in-production')
        return jwt.encode(payload, secret_key, algorithm='HS256')
    
    @staticmethod
    def verify_token(token):
        try:
            secret_key = os.environ.get('JWT_SECRET_KEY', 'dev-secret-key-change-in-production')
            payload = jwt.decode(token, secret_key, algorithms=['HS256'])
            return payload
        except (jwt.ExpiredSignatureError, jwt.InvalidTokenError):
            return None
    
    def to_dict(self, include_sensitive=False):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'full_name': self.full_name,
            'department': self.department,
            'role': self.role,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'last_login': self.last_login.isoformat() if self.last_login else None
        }
    
    @staticmethod
    def get_valid_roles():
        return ['admin', 'operator', 'viewer']


class Incident(db.Model):
    """Incident model representing an emergency report."""
    
    __tablename__ = 'incidents'
    
    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(50), nullable=False, default='Other')
    severity = db.Column(db.String(20), nullable=False, default='Medium')
    summary = db.Column(db.Text, nullable=True)
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)
    image_url = db.Column(db.String(255), nullable=True)
    phone = db.Column(db.String(20), nullable=True)
    status = db.Column(db.String(20), nullable=False, default='Pending')
    cluster_id = db.Column(db.Integer, nullable=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Incident {self.id}: {self.category} - {self.severity}>'
    
    def to_dict(self):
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
        return ['Fire', 'Flood', 'Medical', 'Accident', 'Collapse', 'Other']
    
    @staticmethod
    def get_valid_severities():
        return ['High', 'Medium', 'Low']
    
    @staticmethod
    def get_valid_statuses():
        return ['Pending', 'In Progress', 'Resolved']


class IncidentCluster(db.Model):
    """Model representing a cluster of nearby incidents (hotspot)."""
    
    __tablename__ = 'incident_clusters'
    
    id = db.Column(db.Integer, primary_key=True)
    center_lat = db.Column(db.Float, nullable=False)
    center_lon = db.Column(db.Float, nullable=False)
    incident_count = db.Column(db.Integer, default=0)
    severity = db.Column(db.String(20), nullable=False)
    summary = db.Column(db.Text, nullable=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'center_lat': self.center_lat,
            'center_lon': self.center_lon,
            'incident_count': self.incident_count,
            'severity': self.severity,
            'summary': self.summary,
            'timestamp': self.timestamp.isoformat() if self.timestamp else None
        }
