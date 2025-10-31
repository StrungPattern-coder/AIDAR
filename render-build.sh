#!/bin/bash

# AIDAR Deployment Script for Render
# This script sets up the backend for deployment

echo "Starting AIDAR Backend Deployment..."

# Install Python dependencies
pip install -r backend/requirements.txt

# Navigate to backend directory
cd backend

# Initialize database
python init_db.py

echo "Backend deployment complete!"
