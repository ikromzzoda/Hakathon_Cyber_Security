#!/bin/bash
# Quick Development Setup - Linux/macOS

echo "Setting up CyberShield Network development environment..."

# Create venv using Python 3.10 if available
if command -v python3.10 >/dev/null 2>&1; then
	python3.10 -m venv .venv
else
	python3 -m venv .venv
fi
source .venv/bin/activate

# Install dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "========================================="
echo "Setup Complete!"
echo "========================================="
echo ""
echo "To start the system:"
echo "  - Windows: run start.bat"
echo "  - Linux/macOS: run start.sh"
echo ""
echo "Or manually:"
echo "  1. Activate venv: source .venv/bin/activate"
echo "  2. Backend: cd backend && python app.py"
echo "  3. Frontend: cd frontend && streamlit run app.py"
echo ""
