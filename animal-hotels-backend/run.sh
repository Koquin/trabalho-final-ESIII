#!/bin/bash

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

# Run the backend server
echo "🚀 Starting backend server..."
python -m src.main
