"""
Database initialization script.
Run this to create database tables and optionally seed sample data.
"""
import sys
from app import create_app
from utils.db_utils import init_database, seed_sample_data


def main():
    """Initialize database with tables and optional sample data."""
    print("=" * 60)
    print("AIDAR Database Initialization")
    print("=" * 60)
    
    # Create app
    app = create_app('development')
    
    # Initialize database
    print("\nCreating database tables...")
    init_database(app)
    
    # Ask if user wants to seed sample data
    if len(sys.argv) > 1 and sys.argv[1] == '--seed':
        print("\nSeeding sample data...")
        seed_sample_data(app)
        print("✓ Sample data added successfully!")
    else:
        print("\nSkipping sample data.")
        print("Run with '--seed' flag to add sample data: python init_db.py --seed")
    
    print("\n" + "=" * 60)
    print("Database initialization complete!")
    print("=" * 60)


if __name__ == '__main__':
    main()
