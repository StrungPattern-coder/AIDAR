"""
Report routes for handling incident submissions.
Endpoint: POST /api/report
"""
import os
import base64
from datetime import datetime
from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename

from models import db, Incident
from ai import classify_incident, detect_severity, summarize_text
from utils.geo_utils import validate_coordinates
from config import Config

# Create blueprint
report_bp = Blueprint('report', __name__)


def allowed_file(filename):
    """Check if uploaded file has allowed extension."""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in Config.ALLOWED_EXTENSIONS


def save_uploaded_file(file_data, file_extension='jpg'):
    """
    Save base64-encoded file data to disk.
    
    Args:
        file_data: Base64-encoded file data
        file_extension: File extension
        
    Returns:
        str: Path to saved file or None
    """
    try:
        # Decode base64 data
        if ',' in file_data:
            file_data = file_data.split(',')[1]  # Remove data:image/jpeg;base64, prefix
        
        file_bytes = base64.b64decode(file_data)
        
        # Generate unique filename
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"incident_{timestamp}.{file_extension}"
        filepath = os.path.join(Config.UPLOAD_FOLDER, filename)
        
        # Ensure upload directory exists
        os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)
        
        # Save file
        with open(filepath, 'wb') as f:
            f.write(file_bytes)
        
        return filepath
    except Exception as e:
        print(f"Error saving file: {e}")
        return None


@report_bp.route('/report', methods=['POST'])
def submit_report():
    """
    Submit a new incident report.
    
    Expected JSON payload:
    {
        "description": "Incident description",
        "latitude": 40.7128,
        "longitude": -74.0060,
        "phone": "+1234567890" (optional),
        "image": "base64_encoded_image" (optional)
    }
    
    Returns:
        JSON response with incident details and AI analysis
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        description = data.get('description', '').strip()
        if not description:
            return jsonify({'error': 'Description is required'}), 400
        
        # Validate location
        try:
            latitude = float(data.get('latitude', 0))
            longitude = float(data.get('longitude', 0))
        except (ValueError, TypeError):
            return jsonify({'error': 'Invalid coordinates'}), 400
        
        if not validate_coordinates(latitude, longitude):
            return jsonify({'error': 'Coordinates out of valid range'}), 400
        
        # Optional fields
        phone = data.get('phone', '').strip() or None
        image_data = data.get('image')
        
        # Process image if provided
        image_url = None
        if image_data:
            image_url = save_uploaded_file(image_data)
        
        # Run AI analysis
        print("Running AI classification...")
        category = classify_incident(description)
        
        print("Detecting severity...")
        severity = detect_severity(description)
        
        print("Generating summary...")
        summary = summarize_text(description)
        
        # Create incident record
        incident = Incident(
            description=description,
            category=category,
            severity=severity,
            summary=summary,
            latitude=latitude,
            longitude=longitude,
            image_url=image_url,
            phone=phone,
            status='Pending'
        )
        
        # Save to database
        db.session.add(incident)
        db.session.commit()
        
        print(f"Incident {incident.id} created successfully!")
        
        # Return response
        return jsonify({
            'success': True,
            'incident': incident.to_dict(),
            'message': 'Report submitted successfully'
        }), 201
        
    except Exception as e:
        db.session.rollback()
        print(f"Error processing report: {e}")
        return jsonify({'error': 'Failed to process report', 'details': str(e)}), 500


@report_bp.route('/report/<int:incident_id>', methods=['GET'])
def get_report(incident_id):
    """
    Get details of a specific incident report.
    
    Args:
        incident_id: ID of the incident
        
    Returns:
        JSON response with incident details
    """
    try:
        incident = Incident.query.get(incident_id)
        
        if not incident:
            return jsonify({'error': 'Incident not found'}), 404
        
        return jsonify({
            'success': True,
            'incident': incident.to_dict()
        }), 200
        
    except Exception as e:
        print(f"Error retrieving incident: {e}")
        return jsonify({'error': 'Failed to retrieve incident'}), 500


@report_bp.route('/report/test', methods=['GET'])
def test_report():
    """
    Test endpoint to verify the report API is working.
    
    Returns:
        JSON response with status
    """
    return jsonify({
        'success': True,
        'message': 'Report API is working',
        'endpoints': {
            'submit': 'POST /api/report',
            'get': 'GET /api/report/<id>'
        }
    }), 200
