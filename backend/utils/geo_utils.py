"""
Geographic utilities for handling location data and distance calculations.
"""
import math
from typing import Tuple, Optional


def calculate_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Calculate the great circle distance between two points on Earth.
    
    Uses the Haversine formula.
    
    Args:
        lat1, lon1: Latitude and longitude of first point (degrees)
        lat2, lon2: Latitude and longitude of second point (degrees)
        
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


def validate_coordinates(latitude: float, longitude: float) -> bool:
    """
    Validate if coordinates are within valid ranges.
    
    Args:
        latitude: Latitude value
        longitude: Longitude value
        
    Returns:
        bool: True if valid, False otherwise
    """
    if not isinstance(latitude, (int, float)) or not isinstance(longitude, (int, float)):
        return False
    
    # Valid latitude range: -90 to 90
    if latitude < -90 or latitude > 90:
        return False
    
    # Valid longitude range: -180 to 180
    if longitude < -180 or longitude > 180:
        return False
    
    return True


def format_coordinates(latitude: float, longitude: float, precision: int = 6) -> str:
    """
    Format coordinates as a human-readable string.
    
    Args:
        latitude: Latitude value
        longitude: Longitude value
        precision: Decimal places
        
    Returns:
        str: Formatted coordinate string
    """
    lat_dir = 'N' if latitude >= 0 else 'S'
    lon_dir = 'E' if longitude >= 0 else 'W'
    
    return f"{abs(latitude):.{precision}f}°{lat_dir}, {abs(longitude):.{precision}f}°{lon_dir}"


def parse_coordinates(coord_string: str) -> Optional[Tuple[float, float]]:
    """
    Parse a coordinate string into latitude and longitude.
    
    Supports formats like:
    - "40.7128, -74.0060"
    - "40.7128°N, 74.0060°W"
    
    Args:
        coord_string: String containing coordinates
        
    Returns:
        tuple: (latitude, longitude) or None if invalid
    """
    try:
        # Remove degree symbols and direction indicators
        cleaned = coord_string.replace('°', '').replace('N', '').replace('S', '')
        cleaned = cleaned.replace('E', '').replace('W', '')
        
        # Split by comma
        parts = [p.strip() for p in cleaned.split(',')]
        
        if len(parts) != 2:
            return None
        
        lat = float(parts[0])
        lon = float(parts[1])
        
        # Handle direction indicators in original string
        if 'S' in coord_string.upper():
            lat = -abs(lat)
        if 'W' in coord_string.upper():
            lon = -abs(lon)
        
        if validate_coordinates(lat, lon):
            return (lat, lon)
        
        return None
    except (ValueError, IndexError):
        return None


def get_bounding_box(
    center_lat: float,
    center_lon: float,
    radius_km: float
) -> Tuple[float, float, float, float]:
    """
    Calculate bounding box around a center point.
    
    Returns the min/max latitude and longitude that encompasses
    a circular area with the given radius.
    
    Args:
        center_lat: Center latitude
        center_lon: Center longitude
        radius_km: Radius in kilometers
        
    Returns:
        tuple: (min_lat, max_lat, min_lon, max_lon)
    """
    # Earth's radius in kilometers
    earth_radius = 6371.0
    
    # Angular distance in radians
    angular_distance = radius_km / earth_radius
    
    # Calculate latitude bounds
    min_lat = center_lat - math.degrees(angular_distance)
    max_lat = center_lat + math.degrees(angular_distance)
    
    # Calculate longitude bounds (accounting for latitude)
    delta_lon = math.degrees(angular_distance / math.cos(math.radians(center_lat)))
    min_lon = center_lon - delta_lon
    max_lon = center_lon + delta_lon
    
    # Clamp to valid ranges
    min_lat = max(min_lat, -90)
    max_lat = min(max_lat, 90)
    min_lon = max(min_lon, -180)
    max_lon = min(max_lon, 180)
    
    return (min_lat, max_lat, min_lon, max_lon)


def is_within_radius(
    lat1: float,
    lon1: float,
    lat2: float,
    lon2: float,
    radius_km: float
) -> bool:
    """
    Check if two points are within a given radius.
    
    Args:
        lat1, lon1: First point coordinates
        lat2, lon2: Second point coordinates
        radius_km: Maximum distance in kilometers
        
    Returns:
        bool: True if within radius, False otherwise
    """
    distance = calculate_distance(lat1, lon1, lat2, lon2)
    return distance <= radius_km


def geocode_to_address(latitude: float, longitude: float) -> Optional[str]:
    """
    Reverse geocode coordinates to an address (stub).
    
    In production, integrate with a service like:
    - Google Maps Geocoding API
    - Nominatim (OpenStreetMap)
    - Mapbox Geocoding API
    
    Args:
        latitude: Latitude
        longitude: Longitude
        
    Returns:
        str: Address or None
    """
    # Stub implementation - integrate with geocoding service
    return f"Location: {format_coordinates(latitude, longitude)}"
