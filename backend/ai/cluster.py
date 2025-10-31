"""
Geographic Clustering Module
Detects hotspots by clustering nearby incidents using geographic coordinates.
Uses DBSCAN algorithm for density-based spatial clustering.
"""
import math
from typing import List, Dict, Tuple
from collections import defaultdict


def haversine_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Calculate the great circle distance between two points on Earth.
    
    Uses the Haversine formula to calculate distance in kilometers.
    
    Args:
        lat1, lon1: Latitude and longitude of first point (in degrees)
        lat2, lon2: Latitude and longitude of second point (in degrees)
        
    Returns:
        float: Distance in kilometers
    """
    # Convert to radians
    lat1_rad = math.radians(lat1)
    lon1_rad = math.radians(lon1)
    lat2_rad = math.radians(lat2)
    lon2_rad = math.radians(lon2)
    
    # Haversine formula
    dlat = lat2_rad - lat1_rad
    dlon = lon2_rad - lon1_rad
    
    a = math.sin(dlat/2)**2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a))
    
    # Earth's radius in kilometers
    r = 6371
    
    return c * r


def cluster_incidents(
    incidents: List[Dict],
    radius_km: float = 2.0,
    min_samples: int = 2
) -> Dict[int, List[int]]:
    """
    Cluster incidents based on geographic proximity using DBSCAN-like algorithm.
    
    Args:
        incidents: List of incident dictionaries with 'id', 'latitude', 'longitude'
        radius_km: Maximum distance between incidents in same cluster (km)
        min_samples: Minimum number of incidents to form a cluster
        
    Returns:
        dict: Mapping of cluster_id to list of incident IDs
              Cluster ID -1 means noise (not part of any cluster)
    """
    if not incidents:
        return {}
    
    n = len(incidents)
    visited = [False] * n
    cluster_id = 0
    clusters = defaultdict(list)
    
    def get_neighbors(idx: int) -> List[int]:
        """Find all incidents within radius_km of the given incident."""
        neighbors = []
        incident = incidents[idx]
        
        for i, other in enumerate(incidents):
            if i == idx:
                continue
                
            dist = haversine_distance(
                incident['latitude'], incident['longitude'],
                other['latitude'], other['longitude']
            )
            
            if dist <= radius_km:
                neighbors.append(i)
        
        return neighbors
    
    def expand_cluster(idx: int, neighbors: List[int], cluster_id: int):
        """Expand cluster by adding all density-reachable incidents."""
        clusters[cluster_id].append(incidents[idx]['id'])
        visited[idx] = True
        
        i = 0
        while i < len(neighbors):
            neighbor_idx = neighbors[i]
            
            if not visited[neighbor_idx]:
                visited[neighbor_idx] = True
                new_neighbors = get_neighbors(neighbor_idx)
                
                if len(new_neighbors) >= min_samples - 1:
                    neighbors.extend(new_neighbors)
                
                # Add to cluster
                already_clustered = False
                for cid, members in clusters.items():
                    if incidents[neighbor_idx]['id'] in members:
                        already_clustered = True
                        break
                
                if not already_clustered:
                    clusters[cluster_id].append(incidents[neighbor_idx]['id'])
            
            i += 1
    
    # DBSCAN-like clustering
    for idx in range(n):
        if visited[idx]:
            continue
        
        visited[idx] = True
        neighbors = get_neighbors(idx)
        
        if len(neighbors) >= min_samples - 1:
            # Start a new cluster
            expand_cluster(idx, neighbors, cluster_id)
            cluster_id += 1
        else:
            # Mark as noise
            clusters[-1].append(incidents[idx]['id'])
    
    return dict(clusters)


def find_hotspots(
    incidents: List[Dict],
    radius_km: float = 2.0,
    min_incidents: int = 2
) -> List[Dict]:
    """
    Identify hotspot areas with multiple incidents.
    
    Args:
        incidents: List of incident dictionaries
        radius_km: Clustering radius in kilometers
        min_incidents: Minimum incidents to consider as hotspot
        
    Returns:
        list: List of hotspot dictionaries with center coordinates and metadata
    """
    if not incidents or len(incidents) < min_incidents:
        return []
    
    # Perform clustering
    clusters = cluster_incidents(incidents, radius_km, min_incidents)
    
    hotspots = []
    
    # Define severity order for sorting
    severity_order = {'High': 3, 'Medium': 2, 'Low': 1}
    
    for cluster_id, incident_ids in clusters.items():
        # Skip noise cluster (-1) and small clusters
        if cluster_id == -1 or len(incident_ids) < min_incidents:
            continue
        
        # Get incidents in this cluster
        cluster_incidents_list = [inc for inc in incidents if inc['id'] in incident_ids]
        
        # Calculate cluster center (centroid)
        center_lat = sum(inc['latitude'] for inc in cluster_incidents_list) / len(cluster_incidents_list)
        center_lon = sum(inc['longitude'] for inc in cluster_incidents_list) / len(cluster_incidents_list)
        
        # Determine cluster severity (use highest severity)
        cluster_severity = max(
            (inc.get('severity', 'Medium') for inc in cluster_incidents_list),
            key=lambda s: severity_order.get(s, 0)
        )
        
        # Collect categories
        categories = [inc.get('category', 'Other') for inc in cluster_incidents_list]
        category_counts = defaultdict(int)
        for cat in categories:
            category_counts[cat] += 1
        
        # Most common category
        dominant_category = max(category_counts.items(), key=lambda x: x[1])[0]
        
        # Create hotspot summary
        hotspot = {
            'cluster_id': cluster_id,
            'center_lat': center_lat,
            'center_lon': center_lon,
            'incident_count': len(incident_ids),
            'incident_ids': incident_ids,
            'severity': cluster_severity,
            'dominant_category': dominant_category,
            'categories': dict(category_counts),
            'summary': generate_hotspot_summary(cluster_incidents_list, dominant_category)
        }
        
        hotspots.append(hotspot)
    
    # Sort by severity and incident count
    hotspots.sort(
        key=lambda h: (
            severity_order.get(h['severity'], 0),
            h['incident_count']
        ),
        reverse=True
    )
    
    return hotspots


def generate_hotspot_summary(incidents: List[Dict], category: str) -> str:
    """
    Generate a summary description for a hotspot cluster.
    
    Args:
        incidents: List of incidents in the cluster
        category: Dominant category
        
    Returns:
        str: Summary text
    """
    count = len(incidents)
    
    if count == 2:
        return f"Multiple {category.lower()} incidents reported in this area"
    elif count <= 5:
        return f"{count} {category.lower()} incidents clustered in this location"
    else:
        return f"Major hotspot: {count} {category.lower()} incidents requiring immediate attention"


def assign_clusters_to_incidents(
    incidents: List[Dict],
    radius_km: float = 2.0,
    min_samples: int = 2
) -> List[Dict]:
    """
    Assign cluster IDs to incidents and return updated list.
    
    Args:
        incidents: List of incident dictionaries
        radius_km: Clustering radius
        min_samples: Minimum cluster size
        
    Returns:
        list: Updated incidents with cluster_id field
    """
    clusters = cluster_incidents(incidents, radius_km, min_samples)
    
    # Create reverse mapping: incident_id -> cluster_id
    incident_to_cluster = {}
    for cluster_id, incident_ids in clusters.items():
        for incident_id in incident_ids:
            incident_to_cluster[incident_id] = cluster_id
    
    # Update incidents with cluster IDs
    updated_incidents = []
    for incident in incidents:
        incident_copy = incident.copy()
        incident_id = incident['id']
        cluster_id = incident_to_cluster.get(incident_id, None)
        
        # Only assign valid cluster IDs (not -1 for noise)
        if cluster_id is not None and cluster_id >= 0:
            incident_copy['cluster_id'] = cluster_id
        else:
            incident_copy['cluster_id'] = None
        
        updated_incidents.append(incident_copy)
    
    return updated_incidents


def get_cluster_statistics(incidents: List[Dict]) -> Dict:
    """
    Calculate statistics about incident clustering.
    
    Args:
        incidents: List of incidents with cluster_id
        
    Returns:
        dict: Statistics including cluster count, largest cluster, etc.
    """
    cluster_counts = defaultdict(int)
    
    for incident in incidents:
        cluster_id = incident.get('cluster_id')
        if cluster_id is not None and cluster_id >= 0:
            cluster_counts[cluster_id] += 1
    
    if not cluster_counts:
        return {
            'total_clusters': 0,
            'total_clustered_incidents': 0,
            'largest_cluster_size': 0,
            'average_cluster_size': 0.0
        }
    
    total_clustered = sum(cluster_counts.values())
    largest = max(cluster_counts.values())
    average = total_clustered / len(cluster_counts)
    
    return {
        'total_clusters': len(cluster_counts),
        'total_clustered_incidents': total_clustered,
        'largest_cluster_size': largest,
        'average_cluster_size': round(average, 2)
    }
