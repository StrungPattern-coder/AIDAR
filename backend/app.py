"""
AIDAR - AI-Powered Instant Disaster Assistance & Response
Main Flask application entry point.
"""
import os
from flask import Flask, jsonify
from flask_cors import CORS

from config import config
from models import db
from routes import report_bp, dashboard_bp
from routes.auth import auth_bp


def create_app(config_name='development'):
    """
    Create and configure the Flask application.
    
    Args:
        config_name: Configuration environment (development, production, testing)
        
    Returns:
        Flask app instance
    """
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config[config_name])
    config[config_name].init_app(app)
    
    # Initialize extensions
    db.init_app(app)
    
    # Enable CORS
    CORS(app, resources={
        r"/api/*": {
            "origins": app.config['CORS_ORIGINS'],
            "methods": ["GET", "POST", "PATCH", "PUT", "DELETE", "OPTIONS"],
            "allow_headers": ["Content-Type", "Authorization"]
        }
    })
    
    # Register blueprints with API prefix
    app.register_blueprint(report_bp, url_prefix='/api')
    app.register_blueprint(dashboard_bp, url_prefix='/api')
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    
    # Create database tables
    with app.app_context():
        db.create_all()
        print("✓ Database tables created")
    
    # Root endpoint
    @app.route('/')
    def index():
        """Root endpoint with API information."""
        return jsonify({
            'name': 'AIDAR API',
            'version': '1.0.0',
            'description': 'AI-Powered Instant Disaster Assistance & Response',
            'endpoints': {
                'auth': {
                    'login': 'POST /api/auth/login',
                    'register': 'POST /api/auth/register',
                    'verify': 'GET /api/auth/verify',
                    'logout': 'POST /api/auth/logout',
                    'me': 'GET /api/auth/me'
                },
                'report': {
                    'submit': 'POST /api/report',
                    'get': 'GET /api/report/<id>',
                    'test': 'GET /api/report/test'
                },
                'dashboard': {
                    'list': 'GET /api/incidents',
                    'update': 'PATCH /api/incidents/<id>',
                    'stats': 'GET /api/incidents/stats',
                    'hotspots': 'GET /api/hotspots',
                    'clusters': 'POST /api/incidents/update-clusters',
                    'test': 'GET /api/dashboard/test'
                }
            },
            'docs': 'See README.md for detailed API documentation'
        })
    
    # Health check endpoint
    @app.route('/health')
    def health():
        """Health check endpoint."""
        return jsonify({
            'status': 'healthy',
            'database': 'connected',
            'ai_modules': 'loaded'
        })
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 errors."""
        return jsonify({'error': 'Endpoint not found'}), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 errors."""
        db.session.rollback()
        return jsonify({'error': 'Internal server error'}), 500
    
    return app


if __name__ == '__main__':
    # Get environment from environment variable
    env = os.getenv('FLASK_ENV', 'development')
    
    # Create app
    app = create_app(env)
    
    print("=" * 60)
    print("AIDAR - AI-Powered Instant Disaster Assistance & Response")
    print("=" * 60)
    print(f"Environment: {env}")
    print(f"Database: {app.config['SQLALCHEMY_DATABASE_URI']}")
    print(f"CORS Origins: {app.config['CORS_ORIGINS']}")
    print("=" * 60)
    print("\nStarting server...")
    print("API available at: http://localhost:5001")
    print("=" * 60)
    
    # Run app (using port 5001 to avoid macOS AirPlay on 5000)
    app.run(
        host='0.0.0.0',
        port=5001,
        debug=app.config['DEBUG']
    )
