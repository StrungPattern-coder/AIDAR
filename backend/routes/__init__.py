"""
Routes package initialization.
"""

from .report import report_bp
from .dashboard import dashboard_bp

__all__ = ['report_bp', 'dashboard_bp']
