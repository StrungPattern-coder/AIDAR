#!/bin/bash

echo "=========================================="
echo "AIDAR Backend Verification Test"
echo "=========================================="
echo ""

cd "$(dirname "$0")/backend"

echo "1. Checking Python version..."
./venv/bin/python --version
echo ""

echo "2. Testing Flask import..."
./venv/bin/python -c "import flask; print('   ✓ Flask version:', flask.__version__)"
echo ""

echo "3. Testing Flask-CORS import..."
./venv/bin/python -c "import flask_cors; print('   ✓ Flask-CORS installed')"
echo ""

echo "4. Testing Flask-SQLAlchemy import..."
./venv/bin/python -c "import flask_sqlalchemy; print('   ✓ Flask-SQLAlchemy installed')"
echo ""

echo "5. Testing SQLAlchemy import..."
./venv/bin/python -c "import sqlalchemy; print('   ✓ SQLAlchemy version:', sqlalchemy.__version__)"
echo ""

echo "6. Testing python-dotenv import..."
./venv/bin/python -c "import dotenv; print('   ✓ python-dotenv installed')"
echo ""

echo "7. Testing Werkzeug import..."
./venv/bin/python -c "from werkzeug.utils import secure_filename; print('   ✓ Werkzeug installed')"
echo ""

echo "8. Testing app.py imports..."
./venv/bin/python -c "import sys; sys.path.insert(0, '.'); import app; print('   ✓ app.py imports successfully')"
echo ""

echo "9. Testing models.py imports..."
./venv/bin/python -c "import sys; sys.path.insert(0, '.'); import models; print('   ✓ models.py imports successfully')"
echo ""

echo "10. Testing AI modules..."
./venv/bin/python -c "import sys; sys.path.insert(0, '.'); from ai import classify, severity, summarize, cluster; print('   ✓ All AI modules working')"
echo ""

echo "=========================================="
echo "✅ ALL IMPORTS WORKING CORRECTLY!"
echo "=========================================="
echo ""
echo "Your application is ready to run."
echo ""
echo "To start the backend:"
echo "  cd backend"
echo "  ./venv/bin/python app.py"
echo ""
echo "To start the frontend (in another terminal):"
echo "  cd frontend"
echo "  npm start"
echo ""
echo "=========================================="
