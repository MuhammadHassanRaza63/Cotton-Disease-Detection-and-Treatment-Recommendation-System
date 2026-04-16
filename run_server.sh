#!/bin/bash

# Run server script (Linux/Mac)

echo ""
echo "========================================"
echo "Starting Cotton Disease AI Server"
echo "========================================"
echo ""

cd "$(dirname "$0")"

# Activate virtual environment
source venv/bin/activate

# Start Django server
cd cotton_disease_project
echo "Server running at: http://localhost:8000/api/index/"
echo "Press Ctrl+C to stop the server"
echo ""
python manage.py runserver
