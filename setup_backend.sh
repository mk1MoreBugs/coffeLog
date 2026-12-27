#!/bin/bash

# CoffeLog Backend Setup Script
# This script installs dependencies using requirements.txt

set -e

BACKEND_DIR="${BASH_SOURCE[0]%/*}/backend"
cd "$BACKEND_DIR"

echo "=== Installing Python dependencies ==="

# Check if virtual environment exists, if not create it
if [ ! -d .venv ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
    
    # Activate virtual environment
    source .venv/bin/activate
    
    # Upgrade pip and install packages from requirements.txt
    echo "Installing packages from requirements.txt..."
    pip install --upgrade pip
    pip install -r requirements.txt
    
    echo "=== Dependencies installed successfully ==="
else
    echo "Virtual environment already exists."
fi

echo ""
echo "=== Backend setup complete ==="
echo ""
echo "To start Django server:"
echo "  python manage.py runserver 0.0.0.0:8000"
echo ""
echo "Or use Docker (see docker-compose.yml):"
echo "  cd .."
echo "  docker-compose up -d"
