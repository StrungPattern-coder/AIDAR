# AIDAR API Documentation

Complete API reference for the AIDAR emergency reporting system.

## Base URL

**Local Development:**
```
http://localhost:5000/api
```

**Production:**
```
https://your-domain.com/api
```

---

## Endpoints Overview

| Endpoint | Method | Description | Auth Required |
|----------|--------|-------------|---------------|
| `/report` | POST | Submit incident report | No |
| `/report/<id>` | GET | Get specific report | No |
| `/incidents` | GET | List all incidents | No |
| `/incidents/<id>` | PATCH | Update incident status | No* |
| `/incidents/stats` | GET | Get statistics | No |
| `/hotspots` | GET | Get incident hotspots | No |
| `/incidents/update-clusters` | POST | Update incident clusters | No* |

*In production, these should be protected with authentication

---

## Report Endpoints

### Submit Report

Submit a new emergency incident report.

**Endpoint:** `POST /api/report`

**Request Body:**
```json
{
  "description": "Building collapse at Main Street. Multiple people trapped!",
  "latitude": 40.7580,
  "longitude": -73.9855,
  "phone": "+1234567890",
  "image": "data:image/jpeg;base64,/9j/4AAQSkZJRg..."
}
```

**Required Fields:**
- `description` (string): Detailed incident description
- `latitude` (float): GPS latitude (-90 to 90)
- `longitude` (float): GPS longitude (-180 to 180)

**Optional Fields:**
- `phone` (string): Contact phone number
- `image` (string): Base64-encoded image or video

**Response (201 Created):**
```json
{
  "success": true,
  "incident": {
    "id": 123,
    "description": "Building collapse at Main Street. Multiple people trapped!",
    "category": "Collapse",
    "severity": "High",
    "summary": "Building collapse with trapped victims at Main Street.",
    "latitude": 40.7580,
    "longitude": -73.9855,
    "phone": "+1234567890",
    "image_url": "uploads/incident_20240101_120000.jpg",
    "status": "Pending",
    "cluster_id": null,
    "timestamp": "2024-01-01T12:00:00",
    "updated_at": "2024-01-01T12:00:00"
  },
  "message": "Report submitted successfully"
}
```

**Error Responses:**

400 Bad Request:
```json
{
  "error": "Description is required"
}
```

```json
{
  "error": "Coordinates out of valid range"
}
```

500 Internal Server Error:
```json
{
  "error": "Failed to process report",
  "details": "Error message"
}
```

**AI Processing:**

The system automatically:
1. **Classifies** incident into: Fire, Flood, Medical, Accident, Collapse, or Other
2. **Detects severity**: High, Medium, or Low
3. **Generates summary**: Concise description for dashboard
4. **Assigns cluster**: Groups nearby incidents (within 2km)

**Example cURL:**
```bash
curl -X POST http://localhost:5000/api/report \
  -H "Content-Type: application/json" \
  -d '{
    "description": "Fire at 123 Main St",
    "latitude": 40.7580,
    "longitude": -73.9855
  }'
```

---

### Get Report

Retrieve details of a specific incident.

**Endpoint:** `GET /api/report/<incident_id>`

**Parameters:**
- `incident_id` (int): Incident ID

**Response (200 OK):**
```json
{
  "success": true,
  "incident": {
    "id": 123,
    "description": "...",
    "category": "Fire",
    "severity": "High",
    "summary": "...",
    "latitude": 40.7580,
    "longitude": -73.9855,
    "status": "In Progress",
    "timestamp": "2024-01-01T12:00:00"
  }
}
```

**Error Response (404 Not Found):**
```json
{
  "error": "Incident not found"
}
```

---

## Dashboard Endpoints

### List Incidents

Get all incidents with optional filtering and pagination.

**Endpoint:** `GET /api/incidents`

**Query Parameters:**
- `status` (string): Filter by status (Pending, In Progress, Resolved)
- `category` (string): Filter by category (Fire, Flood, Medical, Accident, Collapse, Other)
- `severity` (string): Filter by severity (High, Medium, Low)
- `limit` (int): Max results per page (default: 100, max: 500)
- `offset` (int): Pagination offset (default: 0)

**Response (200 OK):**
```json
{
  "success": true,
  "incidents": [
    {
      "id": 123,
      "description": "...",
      "category": "Fire",
      "severity": "High",
      "summary": "...",
      "status": "Pending",
      "latitude": 40.7580,
      "longitude": -73.9855,
      "timestamp": "2024-01-01T12:00:00"
    },
    // ... more incidents
  ],
  "total": 45,
  "limit": 100,
  "offset": 0
}
```

**Example Requests:**

Get all pending incidents:
```bash
curl http://localhost:5000/api/incidents?status=Pending
```

Get high-severity fires:
```bash
curl http://localhost:5000/api/incidents?category=Fire&severity=High
```

Pagination:
```bash
curl http://localhost:5000/api/incidents?limit=20&offset=40
```

---

### Update Incident Status

Update the status of an incident (typically used by officials).

**Endpoint:** `PATCH /api/incidents/<incident_id>`

**Request Body:**
```json
{
  "status": "In Progress"
}
```

**Valid Status Values:**
- `Pending`
- `In Progress`
- `Resolved`

**Response (200 OK):**
```json
{
  "success": true,
  "incident": {
    "id": 123,
    "status": "In Progress",
    // ... other fields
  },
  "message": "Status updated successfully"
}
```

**Error Responses:**

404 Not Found:
```json
{
  "error": "Incident not found"
}
```

400 Bad Request:
```json
{
  "error": "Invalid status. Must be one of: Pending, In Progress, Resolved"
}
```

**Example:**
```bash
curl -X PATCH http://localhost:5000/api/incidents/123 \
  -H "Content-Type: application/json" \
  -d '{"status": "Resolved"}'
```

---

### Get Statistics

Get aggregate statistics about all incidents.

**Endpoint:** `GET /api/incidents/stats`

**Response (200 OK):**
```json
{
  "success": true,
  "stats": {
    "total": 150,
    "by_status": {
      "Pending": 45,
      "In Progress": 30,
      "Resolved": 75
    },
    "by_severity": {
      "High": 25,
      "Medium": 80,
      "Low": 45
    },
    "by_category": {
      "Fire": 30,
      "Flood": 20,
      "Medical": 40,
      "Accident": 35,
      "Collapse": 15,
      "Other": 10
    }
  }
}
```

---

### Get Hotspots

Identify geographic clusters of incidents (hotspots).

**Endpoint:** `GET /api/hotspots`

**Query Parameters:**
- `radius` (float): Clustering radius in km (default: 2.0)
- `min_incidents` (int): Min incidents per cluster (default: 2)
- `status` (string): Filter by incident status (default: Pending)

**Response (200 OK):**
```json
{
  "success": true,
  "hotspots": [
    {
      "cluster_id": 1,
      "center_lat": 40.7580,
      "center_lon": -73.9855,
      "incident_count": 5,
      "incident_ids": [12, 15, 18, 23, 27],
      "severity": "High",
      "dominant_category": "Fire",
      "categories": {
        "Fire": 4,
        "Medical": 1
      },
      "summary": "Major hotspot: 5 fire incidents requiring immediate attention"
    }
  ],
  "total_hotspots": 3,
  "parameters": {
    "radius_km": 2.0,
    "min_incidents": 2
  }
}
```

**Clustering Algorithm:**
- Uses DBSCAN for geographic clustering
- Groups incidents within specified radius
- Calculates centroid for each cluster
- Determines highest severity in cluster

**Example:**
```bash
curl http://localhost:5000/api/hotspots?radius=3&min_incidents=3
```

---

### Update Clusters

Manually trigger cluster recalculation for all pending incidents.

**Endpoint:** `POST /api/incidents/update-clusters`

**Response (200 OK):**
```json
{
  "success": true,
  "message": "Updated cluster IDs for 15 incidents",
  "total_processed": 20,
  "clustered": 15
}
```

**Note:** Clustering runs automatically when incidents are submitted, but this endpoint allows manual recalculation.

---

## AI Module Details

### Classification

**Categories:**
- **Fire**: fire, flame, smoke, burning, explosion
- **Flood**: flood, water, rain, overflow, submerged
- **Medical**: injured, hurt, bleeding, unconscious, ambulance
- **Accident**: accident, crash, collision, vehicle
- **Collapse**: collapse, building, rubble, trapped
- **Other**: Default if no keywords match

**Method:** Keyword-based pattern matching with frequency scoring

### Severity Detection

**Levels:**
- **High**: trapped, unconscious, critical, severe, multiple casualties
- **Medium**: Default if no strong indicators
- **Low**: minor, small, contained, stable

**Factors:**
- Urgency keywords
- Exclamation marks (!!!)
- ALL CAPS words
- Numbers (casualty counts)

### Summarization

**Method:** Extractive summarization
- Selects most important sentences
- Prioritizes first sentences
- Identifies location and casualty information
- Max 2 sentences by default

### Clustering

**Algorithm:** DBSCAN (Density-Based Spatial Clustering)
- **Default radius:** 2 km
- **Min cluster size:** 2 incidents
- Uses Haversine formula for distance calculation
- Groups nearby incidents into hotspots

---

## Error Codes

| Code | Meaning |
|------|---------|
| 200 | Success |
| 201 | Created |
| 400 | Bad Request (invalid input) |
| 404 | Not Found |
| 500 | Internal Server Error |

---

## Rate Limiting

*Not currently implemented. For production, implement rate limiting per IP:*
- Public endpoints: 100 requests/minute
- Report submission: 10 requests/minute

---

## CORS

The API supports CORS for specified origins (configured in backend/.env):
```
CORS_ORIGINS=http://localhost:3000,https://your-domain.com
```

---

## Examples

### Python
```python
import requests

# Submit report
response = requests.post(
    'http://localhost:5000/api/report',
    json={
        'description': 'Fire emergency!',
        'latitude': 40.7580,
        'longitude': -73.9855
    }
)
print(response.json())

# Get incidents
response = requests.get(
    'http://localhost:5000/api/incidents',
    params={'status': 'Pending', 'severity': 'High'}
)
print(response.json())
```

### JavaScript
```javascript
// Submit report
const report = await fetch('http://localhost:5000/api/report', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    description: 'Fire emergency!',
    latitude: 40.7580,
    longitude: -73.9855
  })
});
const result = await report.json();
console.log(result);

// Get incidents
const response = await fetch(
  'http://localhost:5000/api/incidents?status=Pending'
);
const data = await response.json();
console.log(data.incidents);
```

---

## Testing

Use the included test endpoints:

```bash
# Test report API
curl http://localhost:5000/api/report/test

# Test dashboard API
curl http://localhost:5000/api/dashboard/test

# Health check
curl http://localhost:5000/health
```

---

For more information, see the main [README.md](README.md) and [DEPLOYMENT.md](DEPLOYMENT.md).
