"""
Authentication routes for AIDAR system.
Handles login, registration, and token management for government officials.
"""
from flask import Blueprint, request, jsonify
from datetime import datetime
from models import db, User
from functools import wraps

auth_bp = Blueprint('auth', __name__)


def token_required(f):
    """
    Decorator to protect routes requiring authentication.
    Verifies JWT token in Authorization header.
    """
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        
        # Get token from Authorization header
        if 'Authorization' in request.headers:
            auth_header = request.headers['Authorization']
            try:
                # Expected format: "Bearer <token>"
                token = auth_header.split(' ')[1]
            except IndexError:
                return jsonify({'error': 'Invalid token format'}), 401
        
        if not token:
            return jsonify({'error': 'Authentication token required'}), 401
        
        # Verify token
        payload = User.verify_token(token)
        if not payload:
            return jsonify({'error': 'Invalid or expired token'}), 401
        
        # Get user from database
        user = User.query.get(payload['user_id'])
        if not user or not user.is_active:
            return jsonify({'error': 'User not found or inactive'}), 401
        
        # Pass user to the route
        return f(user, *args, **kwargs)
    
    return decorated


def admin_required(f):
    """
    Decorator to protect routes requiring admin role.
    """
    @wraps(f)
    @token_required
    def decorated(user, *args, **kwargs):
        if user.role != 'admin':
            return jsonify({'error': 'Admin privileges required'}), 403
        return f(user, *args, **kwargs)
    
    return decorated


@auth_bp.route('/login', methods=['POST'])
def login():
    """
    Authenticate government official and generate JWT token.
    """
    try:
        data = request.get_json()
        
        if not data.get('username') or not data.get('password'):
            return jsonify({'error': 'Username and password required'}), 400
        
        user = User.query.filter_by(username=data['username']).first()
        
        if not user:
            return jsonify({'error': 'Invalid username or password'}), 401
        
        if not user.is_active:
            return jsonify({'error': 'Account is deactivated'}), 401
        
        if not user.check_password(data['password']):
            return jsonify({'error': 'Invalid username or password'}), 401
        
        user.last_login = datetime.utcnow()
        db.session.commit()
        
        token = user.generate_token()
        
        return jsonify({
            'message': 'Login successful',
            'token': token,
            'user': user.to_dict()
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Login failed: {str(e)}'}), 500


@auth_bp.route('/verify', methods=['GET'])
@token_required
def verify_token(user):
    """
    Verify if the current token is valid and return user data.
    """
    return jsonify({
        'valid': True,
        'user': user.to_dict()
    }), 200


@auth_bp.route('/logout', methods=['POST'])
@token_required
def logout(user):
    """
    Logout endpoint.
    """
    return jsonify({'message': 'Logout successful'}), 200
