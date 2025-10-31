"""
Database utilities for initialization and session management.
"""
from models import db, Incident, IncidentCluster


def init_database(app):
    """
    Initialize the database with tables.
    
    Args:
        app: Flask application instance
    """
    with app.app_context():
        # Create all tables
        db.create_all()
        print("Database tables created successfully!")


def get_db_session():
    """
    Get the current database session.
    
    Returns:
        Session: SQLAlchemy session
    """
    return db.session


def seed_sample_data(app):
    """
    Seed the database with sample data for testing.
    
    Args:
        app: Flask application instance
    """
    with app.app_context():
        # Check if data already exists
        if Incident.query.first():
            print("Database already contains data. Skipping seed.")
            return
        
        # Sample incidents for testing
        sample_incidents = [
            {
                'description': 'Major fire at downtown building! Multiple floors engulfed in flames. Please send help immediately!',
                'category': 'Fire',
                'severity': 'High',
                'summary': 'Major fire at downtown building with multiple floors affected.',
                'latitude': 40.7580,
                'longitude': -73.9855,
                'status': 'Pending'
            },
            {
                'description': 'Small fire in trash can near central park. Controlled but needs attention.',
                'category': 'Fire',
                'severity': 'Low',
                'summary': 'Small trash can fire near central park.',
                'latitude': 40.7589,
                'longitude': -73.9851,
                'status': 'In Progress'
            },
            {
                'description': 'Severe flooding on Main Street. Water level rising rapidly. Cars submerged.',
                'category': 'Flood',
                'severity': 'High',
                'summary': 'Severe flooding on Main Street with rising water levels.',
                'latitude': 40.7614,
                'longitude': -73.9776,
                'phone': '+1234567890',
                'status': 'Pending'
            },
            {
                'description': 'Car accident at 5th Avenue and 42nd Street. Two vehicles involved. Minor injuries.',
                'category': 'Accident',
                'severity': 'Medium',
                'summary': 'Car accident at 5th Avenue and 42nd Street with minor injuries.',
                'latitude': 40.7549,
                'longitude': -73.9840,
                'status': 'Pending'
            },
            {
                'description': 'Person fell and injured at subway station. Bleeding from head. Need medical assistance urgently!',
                'category': 'Medical',
                'severity': 'High',
                'summary': 'Head injury at subway station requiring urgent medical attention.',
                'latitude': 40.7614,
                'longitude': -73.9776,
                'phone': '+1987654321',
                'status': 'In Progress'
            },
            {
                'description': 'Old building partially collapsed on West Side. Multiple people may be trapped inside!',
                'category': 'Collapse',
                'severity': 'High',
                'summary': 'Building collapse on West Side with potential trapped victims.',
                'latitude': 40.7489,
                'longitude': -73.9680,
                'status': 'Pending'
            },
            {
                'description': 'Minor fender bender at parking lot. No injuries. Insurance info exchanged.',
                'category': 'Accident',
                'severity': 'Low',
                'summary': 'Minor parking lot accident with no injuries.',
                'latitude': 40.7580,
                'longitude': -73.9855,
                'status': 'Resolved'
            },
        ]
        
        # Add incidents to database
        for incident_data in sample_incidents:
            incident = Incident(**incident_data)
            db.session.add(incident)
        
        db.session.commit()
        print(f"Added {len(sample_incidents)} sample incidents to database.")


def clear_database(app):
    """
    Clear all data from the database (use with caution).
    
    Args:
        app: Flask application instance
    """
    with app.app_context():
        db.session.query(Incident).delete()
        db.session.query(IncidentCluster).delete()
        db.session.commit()
        print("Database cleared successfully!")
