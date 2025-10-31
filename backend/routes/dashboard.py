"""
Dashboard routes for officials to view and manage incidents.
Endpoints: GET /api/incidents, PATCH /api/incidents/:id
"""
from flask import Blueprint, request, jsonify
from sqlalchemy import and_, or_

from models import db, Incident
from ai.cluster import find_hotspots, assign_clusters_to_incidents
from config import Config
from routes.auth import token_required

# Create blueprint
dashboard_bp = Blueprint('dashboard', __name__)


@dashboard_bp.route('/incidents', methods=['GET'])
@token_required
def get_incidents(user):
    """
    Get all incidents with optional filtering.
    
    Query parameters:
        - status: Filter by status (Pending, In Progress, Resolved)
        - category: Filter by category (Fire, Flood, etc.)
        - severity: Filter by severity (High, Medium, Low)
        - limit: Maximum number of results (default: 100)
        - offset: Pagination offset (default: 0)
    
    Returns:
        JSON response with list of incidents
    """
    try:
        # Build query
        query = Incident.query
        
        # Apply filters
        status_filter = request.args.get('status')
        if status_filter:
            query = query.filter(Incident.status == status_filter)
        
        category_filter = request.args.get('category')
        if category_filter:
            query = query.filter(Incident.category == category_filter)
        
        severity_filter = request.args.get('severity')
        if severity_filter:
            query = query.filter(Incident.severity == severity_filter)
        
        # Pagination
        limit = min(int(request.args.get('limit', 100)), 500)  # Max 500
        offset = int(request.args.get('offset', 0))
        
        # Order by timestamp (newest first)
        query = query.order_by(Incident.timestamp.desc())
        
        # Get total count before pagination
        total_count = query.count()
        
        # Apply pagination
        incidents = query.limit(limit).offset(offset).all()
        
        # Convert to dict
        incidents_data = [incident.to_dict() for incident in incidents]
        
        return jsonify({
            'success': True,
            'incidents': incidents_data,
            'total': total_count,
            'limit': limit,
            'offset': offset
        }), 200
        
    except Exception as e:
        print(f"Error retrieving incidents: {e}")
        return jsonify({'error': 'Failed to retrieve incidents', 'details': str(e)}), 500


@dashboard_bp.route('/incidents/<int:incident_id>', methods=['PATCH'])
@token_required
def update_incident_status(user, incident_id):
    """
    Update the status of an incident.
    
    Expected JSON payload:
    {
        "status": "In Progress" | "Resolved" | "Pending"
    }
    
    Args:
        incident_id: ID of the incident to update
        
    Returns:
        JSON response with updated incident
    """
    try:
        incident = Incident.query.get(incident_id)
        
        if not incident:
            return jsonify({'error': 'Incident not found'}), 404
        
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        new_status = data.get('status')
        
        # Validate status
        valid_statuses = Incident.get_valid_statuses()
        if new_status not in valid_statuses:
            return jsonify({
                'error': f'Invalid status. Must be one of: {", ".join(valid_statuses)}'
            }), 400
        
        # Update status
        incident.status = new_status
        db.session.commit()
        
        print(f"Incident {incident_id} status updated to: {new_status}")
        
        return jsonify({
            'success': True,
            'incident': incident.to_dict(),
            'message': 'Status updated successfully'
        }), 200
        
    except Exception as e:
        db.session.rollback()
        print(f"Error updating incident: {e}")
        return jsonify({'error': 'Failed to update incident', 'details': str(e)}), 500


@dashboard_bp.route('/incidents/stats', methods=['GET'])
@token_required
def get_incident_stats(user):
    """
    Get statistics about incidents.
    
    Returns:
        JSON response with aggregate statistics
    """
    try:
        # Total incidents
        total = Incident.query.count()
        
        # Count by status
        pending = Incident.query.filter_by(status='Pending').count()
        in_progress = Incident.query.filter_by(status='In Progress').count()
        resolved = Incident.query.filter_by(status='Resolved').count()
        
        # Count by severity
        high_severity = Incident.query.filter_by(severity='High').count()
        medium_severity = Incident.query.filter_by(severity='Medium').count()
        low_severity = Incident.query.filter_by(severity='Low').count()
        
        # Count by category
        categories = {}
        for category in Incident.get_valid_categories():
            count = Incident.query.filter_by(category=category).count()
            if count > 0:
                categories[category] = count
        
        return jsonify({
            'success': True,
            'stats': {
                'total': total,
                'by_status': {
                    'Pending': pending,
                    'In Progress': in_progress,
                    'Resolved': resolved
                },
                'by_severity': {
                    'High': high_severity,
                    'Medium': medium_severity,
                    'Low': low_severity
                },
                'by_category': categories
            }
        }), 200
        
    except Exception as e:
        print(f"Error calculating stats: {e}")
        return jsonify({'error': 'Failed to calculate statistics'}), 500


@dashboard_bp.route('/hotspots', methods=['GET'])
@token_required
def get_hotspots(user):
    """
    Get incident hotspots (clusters of nearby incidents).
    
    Query parameters:
        - radius: Clustering radius in km (default: 2.0)
        - min_incidents: Minimum incidents per cluster (default: 2)
        - status: Filter by incident status
    
    Returns:
        JSON response with hotspot information
    """
    try:
        # Get parameters
        radius_km = float(request.args.get('radius', Config.CLUSTER_RADIUS_KM))
        min_incidents = int(request.args.get('min_incidents', Config.MIN_CLUSTER_SIZE))
        status_filter = request.args.get('status', 'Pending')
        
        # Get active incidents
        query = Incident.query
        if status_filter:
            query = query.filter(Incident.status == status_filter)
        
        incidents = query.all()
        
        if not incidents:
            return jsonify({
                'success': True,
                'hotspots': [],
                'message': 'No incidents found'
            }), 200
        
        # Convert to format expected by clustering algorithm
        incidents_data = [
            {
                'id': inc.id,
                'latitude': inc.latitude,
                'longitude': inc.longitude,
                'category': inc.category,
                'severity': inc.severity
            }
            for inc in incidents
        ]
        
        # Find hotspots
        hotspots = find_hotspots(incidents_data, radius_km, min_incidents)
        
        return jsonify({
            'success': True,
            'hotspots': hotspots,
            'total_hotspots': len(hotspots),
            'parameters': {
                'radius_km': radius_km,
                'min_incidents': min_incidents
            }
        }), 200
        
    except Exception as e:
        print(f"Error finding hotspots: {e}")
        return jsonify({'error': 'Failed to find hotspots', 'details': str(e)}), 500


@dashboard_bp.route('/incidents/update-clusters', methods=['POST'])
@token_required
def update_incident_clusters(user):
    """
    Update cluster IDs for all pending incidents.
    
    This endpoint runs the clustering algorithm and assigns cluster IDs
    to incidents that are close together.
    
    Returns:
        JSON response with clustering results
    """
    try:
        # Get all pending incidents
        incidents = Incident.query.filter_by(status='Pending').all()
        
        if not incidents:
            return jsonify({
                'success': True,
                'message': 'No pending incidents to cluster'
            }), 200
        
        # Convert to format for clustering
        incidents_data = [
            {
                'id': inc.id,
                'latitude': inc.latitude,
                'longitude': inc.longitude,
                'category': inc.category,
                'severity': inc.severity
            }
            for inc in incidents
        ]
        
        # Run clustering
        updated_incidents = assign_clusters_to_incidents(
            incidents_data,
            Config.CLUSTER_RADIUS_KM,
            Config.MIN_CLUSTER_SIZE
        )
        
        # Update database
        clustered_count = 0
        for inc_data in updated_incidents:
            incident = Incident.query.get(inc_data['id'])
            if incident and inc_data.get('cluster_id') is not None:
                incident.cluster_id = inc_data['cluster_id']
                clustered_count += 1
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': f'Updated cluster IDs for {clustered_count} incidents',
            'total_processed': len(incidents),
            'clustered': clustered_count
        }), 200
        
    except Exception as e:
        db.session.rollback()
        print(f"Error updating clusters: {e}")
        return jsonify({'error': 'Failed to update clusters', 'details': str(e)}), 500


@dashboard_bp.route('/dashboard/test', methods=['GET'])
def test_dashboard():
    """
    Test endpoint to verify the dashboard API is working.
    
    Returns:
        JSON response with status
    """
    return jsonify({
        'success': True,
        'message': 'Dashboard API is working',
        'endpoints': {
            'list_incidents': 'GET /api/incidents',
            'update_status': 'PATCH /api/incidents/<id>',
            'statistics': 'GET /api/incidents/stats',
            'hotspots': 'GET /api/hotspots',
            'update_clusters': 'POST /api/incidents/update-clusters'
        }
    }), 200
