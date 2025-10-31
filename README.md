# AIDAR - AI-Powered Instant Disaster Assistance & Response

A web-based disaster management and emergency reporting system that allows citizens to instantly report emergencies without logging in, and enables local authorities to view, prioritize, and respond using an intelligent AI-driven dashboard.

## Features

- **Instant Reporting**: No login required, quick emergency reporting
- **AI Classification**: Automatic categorization of incidents (Fire, Flood, Medical, Accident, Collapse, Other)
- **Severity Detection**: AI-powered severity analysis (High, Medium, Low)
- **Smart Summarization**: Automatic report summarization for quick overview
- **Hotspot Detection**: Clustering of nearby incidents
- **Real-time Dashboard**: Interactive map with live incident updates
- **Status Tracking**: Mark incidents as Pending, In Progress, or Resolved

## Tech Stack

### Backend
- **Framework**: Flask
- **Database**: PostgreSQL / SQLite
- **AI/ML**: Hugging Face Transformers, scikit-learn, spaCy
- **API**: RESTful JSON endpoints

### Frontend
- **Framework**: React
- **Mapping**: Leaflet.js
- **Styling**: CSS3

## Project Structure

```
AIDAR/
│
├── backend/
│   ├── app.py                # Flask server
│   ├── models.py             # Database models
│   ├── config.py             # Configuration
│   ├── ai/
│   │   ├── __init__.py
│   │   ├── classify.py       # Text classification
│   │   ├── severity.py       # Severity detection
│   │   ├── summarize.py      # Text summarization
│   │   └── cluster.py        # Geographic clustering
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── report.py         # Reporting endpoints
│   │   └── dashboard.py      # Dashboard endpoints
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── geo_utils.py      # Geographic utilities
│   │   └── db_utils.py       # Database utilities
│   └── uploads/              # Uploaded images/videos
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   ├── App.js
│   │   └── index.js
│   └── package.json
│
└── database/
    └── schema.sql            # Database schema
```

## Installation

### Prerequisites
- Python 3.8+
- Node.js 14+
- PostgreSQL (optional, SQLite works for development)

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. Initialize the database:
```bash
python init_db.py
```

6. Run the Flask server:
```bash
python app.py
```

Backend will run on `http://localhost:5000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

4. Start the development server:
```bash
npm start
```

Frontend will run on `http://localhost:3000`

## API Endpoints

### POST `/api/report`
Submit a new incident report.

**Request Body:**
```json
{
  "description": "Building collapse at Main Street",
  "latitude": 40.7128,
  "longitude": -74.0060,
  "phone": "+1234567890",
  "image": "base64_encoded_image"
}
```

**Response:**
```json
{
  "id": 1,
  "category": "Collapse",
  "severity": "High",
  "summary": "Building collapse reported at Main Street",
  "cluster_id": 3,
  "status": "Pending"
}
```

### GET `/api/incidents`
Retrieve all active incidents.

**Query Parameters:**
- `status`: Filter by status (Pending, In Progress, Resolved)
- `category`: Filter by category
- `severity`: Filter by severity

### PATCH `/api/incidents/:id`
Update incident status.

**Request Body:**
```json
{
  "status": "In Progress"
}
```

## Deployment

### Using Docker

```bash
docker-compose up -d
```

### Deploy to Render

1. Connect your GitHub repository
2. Set environment variables
3. Deploy as Web Service

### Deploy to Railway

```bash
railway login
railway init
railway up
```

## AI Models Used

- **Classification**: DistilBERT for emergency type detection
- **Summarization**: BART for generating concise summaries
- **Severity**: Rule-based fuzzy logic with keyword analysis
- **Clustering**: DBSCAN for geographic hotspot detection

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License

## Contact

For questions or support, please open an issue on GitHub.
