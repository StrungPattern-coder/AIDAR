# AIDAR Deployment Guide

This guide will help you deploy AIDAR to production using various platforms.

## Table of Contents
- [Local Development](#local-development)
- [Docker Deployment](#docker-deployment)
- [Render Deployment](#render-deployment)
- [Railway Deployment](#railway-deployment)
- [Manual Deployment](#manual-deployment)

---

## Local Development

### Quick Start

1. **Run the setup script:**
```bash
chmod +x setup.sh
./setup.sh
```

2. **Start the backend:**
```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
python app.py
```

3. **Start the frontend (in a new terminal):**
```bash
cd frontend
npm start
```

The application will be available at:
- Frontend: http://localhost:3000
- Backend API: http://localhost:5000

---

## Docker Deployment

### Prerequisites
- Docker
- Docker Compose

### Steps

1. **Build and start all services:**
```bash
docker-compose up -d
```

2. **View logs:**
```bash
docker-compose logs -f
```

3. **Stop services:**
```bash
docker-compose down
```

The application will be available at:
- Frontend: http://localhost:3000
- Backend API: http://localhost:5000
- PostgreSQL: localhost:5432

### Environment Variables

Edit `docker-compose.yml` to configure:
- `SECRET_KEY`: Flask secret key
- `DATABASE_URL`: PostgreSQL connection string
- `CORS_ORIGINS`: Allowed origins for CORS

---

## Render Deployment

### Prerequisites
- GitHub account
- Render account (free tier available)

### Steps

1. **Push your code to GitHub:**
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin <your-repo-url>
git push -u origin main
```

2. **Deploy to Render:**

**Option A: Using render.yaml (Recommended)**
- Go to [Render Dashboard](https://dashboard.render.com/)
- Click "New" → "Blueprint"
- Connect your GitHub repository
- Render will automatically detect `render.yaml` and create services

**Option B: Manual Setup**

a. **Create PostgreSQL Database:**
- New → PostgreSQL
- Name: `aidar-db`
- Plan: Free
- Note the connection string

b. **Create Backend Web Service:**
- New → Web Service
- Connect your repository
- Build Command: `cd backend && pip install -r requirements.txt`
- Start Command: `cd backend && python app.py`
- Environment Variables:
  - `FLASK_ENV`: `production`
  - `DATABASE_URL`: (from database connection string)
  - `SECRET_KEY`: (generate a secure random key)
  - `CORS_ORIGINS`: (your frontend URL)

c. **Create Frontend Static Site:**
- New → Static Site
- Build Command: `cd frontend && npm install && npm run build`
- Publish Directory: `frontend/build`
- Environment Variables:
  - `REACT_APP_API_URL`: (your backend URL + /api)

3. **Initialize Database:**
- Once backend is deployed, go to Shell tab
- Run: `python init_db.py --seed`

---

## Railway Deployment

### Prerequisites
- GitHub account
- Railway account

### Steps

1. **Install Railway CLI:**
```bash
npm install -g @railway/cli
```

2. **Login to Railway:**
```bash
railway login
```

3. **Initialize project:**
```bash
railway init
```

4. **Add PostgreSQL:**
```bash
railway add --plugin postgresql
```

5. **Set environment variables:**
```bash
railway variables set FLASK_ENV=production
railway variables set SECRET_KEY=<your-secret-key>
```

6. **Deploy:**
```bash
railway up
```

7. **Get your deployment URL:**
```bash
railway domain
```

---

## Manual Deployment (VPS/Cloud Server)

### Prerequisites
- Ubuntu 20.04+ server
- Domain name (optional)
- SSH access

### Backend Setup

1. **Install dependencies:**
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv postgresql nginx
```

2. **Clone repository:**
```bash
git clone <your-repo-url>
cd AIDAR
```

3. **Set up Python environment:**
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn
```

4. **Configure PostgreSQL:**
```bash
sudo -u postgres createdb aidar_db
sudo -u postgres createuser aidar_user
sudo -u postgres psql -c "ALTER USER aidar_user PASSWORD 'secure_password';"
```

5. **Set up environment variables:**
```bash
cp .env.example .env
# Edit .env with your settings
nano .env
```

6. **Initialize database:**
```bash
python init_db.py --seed
```

7. **Create systemd service:**
```bash
sudo nano /etc/systemd/system/aidar.service
```

Add:
```ini
[Unit]
Description=AIDAR Backend
After=network.target

[Service]
User=your_username
WorkingDirectory=/path/to/AIDAR/backend
Environment="PATH=/path/to/AIDAR/backend/venv/bin"
ExecStart=/path/to/AIDAR/backend/venv/bin/gunicorn -w 4 -b 0.0.0.0:5000 app:app

[Install]
WantedBy=multi-user.target
```

8. **Start service:**
```bash
sudo systemctl enable aidar
sudo systemctl start aidar
```

### Frontend Setup

1. **Install Node.js:**
```bash
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install nodejs
```

2. **Build frontend:**
```bash
cd frontend
npm install
npm run build
```

3. **Configure Nginx:**
```bash
sudo nano /etc/nginx/sites-available/aidar
```

Add:
```nginx
server {
    listen 80;
    server_name your-domain.com;

    # Frontend
    location / {
        root /path/to/AIDAR/frontend/build;
        try_files $uri $uri/ /index.html;
    }

    # Backend API
    location /api {
        proxy_pass http://localhost:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

4. **Enable site:**
```bash
sudo ln -s /etc/nginx/sites-available/aidar /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### SSL Certificate (Optional)

```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com
```

---

## Environment Variables Reference

### Backend (.env)
```env
FLASK_ENV=production
SECRET_KEY=<secure-random-key>
DATABASE_URL=postgresql://user:password@host:5432/dbname
CORS_ORIGINS=https://your-frontend-url.com
UPLOAD_FOLDER=uploads
MAX_CONTENT_LENGTH=16777216
```

### Frontend (.env)
```env
REACT_APP_API_URL=https://your-backend-url.com/api
REACT_APP_MAP_CENTER_LAT=40.7580
REACT_APP_MAP_CENTER_LON=-73.9855
REACT_APP_MAP_ZOOM=12
```

---

## Troubleshooting

### Backend won't start
- Check database connection: `psql $DATABASE_URL`
- Check logs: `docker-compose logs backend`
- Verify environment variables are set

### Frontend can't connect to backend
- Verify CORS_ORIGINS includes frontend URL
- Check REACT_APP_API_URL is correct
- Check network/firewall settings

### Database errors
- Run migrations: `python init_db.py`
- Check PostgreSQL is running
- Verify database credentials

---

## Production Checklist

- [ ] Change SECRET_KEY to a secure random value
- [ ] Set FLASK_ENV=production
- [ ] Configure proper DATABASE_URL
- [ ] Set correct CORS_ORIGINS
- [ ] Enable HTTPS/SSL
- [ ] Set up database backups
- [ ] Configure logging
- [ ] Set up monitoring
- [ ] Configure rate limiting
- [ ] Test all API endpoints
- [ ] Test frontend functionality
- [ ] Load test the application

---

## Support

For issues or questions:
- Check the main README.md
- Review API documentation
- Open an issue on GitHub
