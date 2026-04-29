#!/bin/bash
# CyberShield Network - macOS/Linux Startup Script

echo "========================================="
echo "CyberShield Network - Startup Script"
echo "========================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python3 is not installed"
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install requirements
echo "Installing dependencies..."
pip install -q -r requirements.txt

# Start backend
echo ""
echo "========================================="
echo "Starting CyberShield Network Backend..."
echo "Backend will run on: http://localhost:5000"
echo "========================================="
echo ""

cd backend
python app.py &
BACKEND_PID=$!

sleep 5

# Start frontend
echo ""
echo "========================================="
echo "Starting CyberShield Network Frontend..."
echo "Frontend will run on: http://localhost:8501"
echo "========================================="
echo ""

cd ../frontend
streamlit run app.py

# Kill backend on exit
trap "kill $BACKEND_PID" EXIT
