#!/bin/bash

# Setup script for Cotton Disease Detection System (Linux/Mac)

echo ""
echo "========================================"
echo "Cotton Disease AI - Setup Script"
echo "========================================"
echo ""

# Navigate to script directory
cd "$(dirname "$0")"

# Check if Python 3.12 is available
echo "[1/5] Checking Python 3.12..."
if ! command -v python3.12 &> /dev/null; then
    echo "ERROR: Python 3.12 not found!"
    echo "Please install Python 3.12 from https://www.python.org/downloads/"
    exit 1
fi
echo "✓ Python 3.12 found"

# Create virtual environment
echo ""
echo "[2/5] Creating virtual environment..."
if [ ! -d "venv" ]; then
    python3.12 -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

# Activate virtual environment
echo ""
echo "[3/5] Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo ""
echo "[4/5] Installing dependencies..."
pip install -q --upgrade pip
pip install -q -r cotton_disease_project/requirements.txt
echo "✓ Dependencies installed"

# Setup database
echo ""
echo "[5/5] Setting up database..."
cd cotton_disease_project
python manage.py migrate -q
python populate_data.py
cd ..
echo "✓ Database setup complete"

echo ""
echo "========================================"
echo "✓ Setup Complete!"
echo "========================================"
echo ""
echo "To start the server, run:"
echo "  ./run_server.sh"
echo ""
echo "Then open http://localhost:8000/api/index/ in your browser"
echo ""
