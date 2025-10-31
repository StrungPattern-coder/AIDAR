"""
Routes package initialization.
"""

from .report import report_bp
from .dashboard import dashboard_bp
from .auth import auth_bp, token_required, admin_required

__all__ = ['report_bp', 'dashboard_bp', 'auth_bp', 'token_required', 'admin_required']
