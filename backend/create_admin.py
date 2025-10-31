#!/usr/bin/env python3
"""
Initialize default admin account for AIDAR system.
Run this script after setting up the database to create the initial admin user.
"""
import os
import sys

# Add backend directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app
from models import db, User


def create_default_admin():
    """Create default admin account if it doesn't exist."""
    app = create_app()
    
    with app.app_context():
        # Check if admin exists
        admin = User.query.filter_by(username='admin').first()
        
        if admin:
            print("❌ Admin user already exists!")
            print(f"   Username: {admin.username}")
            print(f"   Email: {admin.email}")
            print("\nTo reset password, delete the user from database and run this script again.")
            return
        
        # Create admin user
        admin = User(
            username='admin',
            email='admin@aidar.emergency.gov',
            full_name='System Administrator',
            department='Emergency Management',
            role='admin'
        )
        admin.set_password('admin123')  # Default password - CHANGE THIS IN PRODUCTION!
        
        db.session.add(admin)
        db.session.commit()
        
        print("✅ Default admin account created successfully!")
        print("\n" + "="*60)
        print("🔐 DEFAULT ADMIN CREDENTIALS")
        print("="*60)
        print(f"Username: admin")
        print(f"Password: admin123")
        print("="*60)
        print("\n⚠️  IMPORTANT: Change this password immediately after first login!")
        print("   Use: POST /api/auth/change-password\n")


def create_sample_operators():
    """Create sample operator accounts for testing."""
    app = create_app()
    
    with app.app_context():
        sample_users = [
            {
                'username': 'fire_dept',
                'email': 'fire@aidar.emergency.gov',
                'password': 'fire123',
                'full_name': 'Fire Department Operator',
                'department': 'Fire Department',
                'role': 'operator'
            },
            {
                'username': 'police_dept',
                'email': 'police@aidar.emergency.gov',
                'password': 'police123',
                'full_name': 'Police Department Operator',
                'department': 'Police Department',
                'role': 'operator'
            },
            {
                'username': 'medical_ems',
                'email': 'ems@aidar.emergency.gov',
                'password': 'ems123',
                'full_name': 'Emergency Medical Services',
                'department': 'EMS/Ambulance',
                'role': 'operator'
            }
        ]
        
        created = 0
        for user_data in sample_users:
            # Check if user exists
            existing = User.query.filter_by(username=user_data['username']).first()
            if existing:
                print(f"⏭️  User '{user_data['username']}' already exists, skipping...")
                continue
            
            # Create user
            user = User(
                username=user_data['username'],
                email=user_data['email'],
                full_name=user_data['full_name'],
                department=user_data['department'],
                role=user_data['role']
            )
            user.set_password(user_data['password'])
            db.session.add(user)
            created += 1
            print(f"✅ Created user: {user_data['username']} ({user_data['full_name']})")
        
        if created > 0:
            db.session.commit()
            print(f"\n✅ {created} sample operator account(s) created!")
            print("\n" + "="*60)
            print("📋 SAMPLE OPERATOR CREDENTIALS")
            print("="*60)
            for user_data in sample_users:
                print(f"Username: {user_data['username']:<15} Password: {user_data['password']}")
            print("="*60)
        else:
            print("\n✓ All sample operators already exist.")


if __name__ == '__main__':
    print("\n" + "🚨"*30)
    print("AIDAR - User Initialization Script")
    print("🚨"*30 + "\n")
    
    # Create default admin
    create_default_admin()
    
    # Ask if user wants to create sample operators
    print("\n" + "-"*60)
    response = input("Create sample operator accounts? (y/n): ").strip().lower()
    
    if response == 'y':
        print()
        create_sample_operators()
    
    print("\n" + "="*60)
    print("✅ Initialization complete!")
    print("="*60 + "\n")
