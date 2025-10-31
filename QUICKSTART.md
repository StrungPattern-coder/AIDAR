# Quick Start Guide

Get AIDAR up and running in 5 minutes!

## Prerequisites

- Python 3.8+ ([Download](https://www.python.org/downloads/))
- Node.js 14+ ([Download](https://nodejs.org/))
- Git

## Installation Steps

### 1. Clone or Download

```bash
cd ~/Projects
# If you already have the files, skip this
```

### 2. Automated Setup (Recommended)

**On macOS/Linux:**
```bash
chmod +x setup.sh
./setup.sh
```

**On Windows:**
Use Git Bash or run commands manually (see Manual Setup below)

### 3. Start Backend

Open a terminal:
```bash
cd backend
source venv/bin/activate  # Windows: venv\Scripts\activate
python app.py
```

You should see:
```
AIDAR - AI-Powered Instant Disaster Assistance & Response
Environment: development
Database: sqlite:///aidar.db
Starting server...
API available at: http://localhost:5000
```

### 4. Start Frontend

Open a NEW terminal:
```bash
cd frontend
npm start
```

Browser will automatically open to http://localhost:3000

## Manual Setup (Windows or if script fails)

### Backend

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
copy .env.example .env  # Windows
cp .env.example .env    # macOS/Linux

# Initialize database with sample data
python init_db.py --seed

# Start server
python app.py
```

### Frontend

```bash
cd frontend

# Install dependencies
npm install

# Create .env file
copy .env.example .env  # Windows
cp .env.example .env    # macOS/Linux

# Start development server
npm start
```

## Verify Installation

1. **Check Backend:**
   - Open http://localhost:5000
   - You should see API information

2. **Check Frontend:**
   - Open http://localhost:3000
   - You should see "Report Emergency" page

3. **Test Report Submission:**
   - Fill in incident description
   - Click "Submit Report"
   - Check if it shows success message

4. **View Dashboard:**
   - Click "Dashboard" in navigation
   - Should see map with sample incidents

## Common Issues

### Port Already in Use

**Backend (Port 5000):**
```bash
# Find process
lsof -i :5000  # macOS/Linux
netstat -ano | findstr :5000  # Windows

# Kill it or change port in app.py
```

**Frontend (Port 3000):**
```bash
# React will offer to run on different port
# Press Y when prompted
```

### Python Module Not Found

```bash
pip install -r requirements.txt
```

### npm Install Fails

```bash
# Clear cache and retry
npm cache clean --force
npm install
```

### Database Error

```bash
cd backend
python init_db.py --seed
```

### GPS Not Working

- Browser must be HTTPS (or localhost)
- Grant location permission when prompted
- If denied, app uses default NYC coordinates

## Next Steps

### For Development

1. **Read the Documentation:**
   - [README.md](README.md) - Full documentation
   - [API_DOCUMENTATION.md](API_DOCUMENTATION.md) - API reference
   - [DEPLOYMENT.md](DEPLOYMENT.md) - Deployment guide

2. **Test the AI:**
   - Try different incident descriptions
   - Check how AI categorizes them
   - View severity detection

3. **Explore the Code:**
   - `backend/ai/` - AI modules
   - `backend/routes/` - API endpoints
   - `frontend/src/components/` - React components

### For Production

1. **Configure Environment:**
   - Change SECRET_KEY in backend/.env
   - Set production DATABASE_URL
   - Update CORS_ORIGINS

2. **Deploy:**
   - Follow [DEPLOYMENT.md](DEPLOYMENT.md)
   - Use Docker or cloud platform
   - Set up PostgreSQL database

## Features to Try

### Citizen Reporting
1. Submit various incident types:
   - "Fire at Main Street building!"
   - "Flooding on 5th Avenue, water rising"
   - "Car accident, person injured"
   - "Building collapsed, people trapped"

2. Watch AI classify and assign severity

3. Add optional phone number and photo

### Dashboard
1. View all incidents on map
2. Filter by status, category, severity
3. Click markers to see details
4. Update incident status
5. View hotspots (clustered incidents)
6. Check statistics

## Development Tips

### Backend Development
```bash
# Run tests
cd backend
pytest

# Database operations
python init_db.py  # Reset DB
python init_db.py --seed  # Reset with sample data

# Check logs
# Logs appear in terminal where app.py runs
```

### Frontend Development
```bash
# Format code
npm run format

# Build for production
npm run build

# Serve production build
npm install -g serve
serve -s build
```

### API Testing
```bash
# Using curl
curl http://localhost:5000/health
curl http://localhost:5000/api/incidents

# Using httpie
http localhost:5000/api/report description="Test" latitude=40.7 longitude=-73.9

# Using Postman
# Import API_DOCUMENTATION.md examples
```

## Architecture Overview

```
┌─────────────┐
│   Browser   │
│  (React)    │
└──────┬──────┘
       │ HTTP/JSON
       ▼
┌─────────────┐     ┌─────────────┐
│   Flask     │────▶│     AI      │
│   Backend   │     │   Modules   │
└──────┬──────┘     └─────────────┘
       │
       ▼
┌─────────────┐
│  PostgreSQL │
│  Database   │
└─────────────┘
```

## Project Structure

```
AIDAR/
├── backend/           # Flask API
│   ├── ai/           # AI modules
│   ├── routes/       # API endpoints
│   ├── utils/        # Utilities
│   ├── app.py        # Main app
│   └── models.py     # Database models
│
├── frontend/         # React app
│   ├── src/
│   │   ├── components/  # UI components
│   │   └── services/    # API client
│   └── public/
│
└── database/         # SQL schema
```

## Support

Need help?
1. Check [README.md](README.md) for detailed docs
2. Review [API_DOCUMENTATION.md](API_DOCUMENTATION.md)
3. See [DEPLOYMENT.md](DEPLOYMENT.md) for deployment
4. Open an issue on GitHub

## What's Next?

- ✅ Local development working
- 🚀 Deploy to production (see DEPLOYMENT.md)
- 🔐 Add authentication for officials
- 📱 Build mobile app
- 🔔 Add SMS notifications
- 📊 Advanced analytics dashboard
- 🤖 Improve AI models

---

**You're ready to go! 🎉**

Start the servers and open http://localhost:3000
