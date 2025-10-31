"""
AI module package initialization.
Provides easy access to all AI functionalities.
"""

from .classify import classify_incident
from .severity import detect_severity
from .summarize import summarize_text
from .cluster import cluster_incidents, find_hotspots

__all__ = [
    'classify_incident',
    'detect_severity',
    'summarize_text',
    'cluster_incidents',
    'find_hotspots'
]
