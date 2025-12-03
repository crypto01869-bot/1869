#!/bin/bash

# Rebuild virtual environment with system Python
# Run this to switch from uv-managed Python to system Python

set -e

echo "🔄 Rebuilding virtual environment with system Python..."

# cd backend

# Check system Python
echo "System Python: $(/usr/bin/python --version)"

# Remove old venv
if [ -d ".venv" ]; then
    echo "Removing old .venv..."
    rm -rf .venv
fi

# Create new venv with system Python
echo "Creating .venv with /usr/bin/python..."
uv venv .venv --python /usr/bin/python

# Activate and verify
source .venv/bin/activate

echo ""
echo "✓ New Python version: $(python --version)"
echo "✓ Python location: $(which python)"
echo "✓ Python executable: $(python -c 'import sys; print(sys.executable)')"

# Install dependencies
echo ""
echo "Installing dependencies with uv..."
# uv pip install -r requirements.txt

echo ""
echo "✅ Rebuild complete!"
echo ""
echo "To verify:"
echo "  cd backend"
echo "  source .venv/bin/activate"
echo "  python --version  # Should show Python 3.13.8"
echo "  python check_gpu.py"
source .venv/bin/activate

uv pip install --upgrade pip setuptools wheel
uv pip install fastapi uvicorn pydantic pytest python-dotenv
