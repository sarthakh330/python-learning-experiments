#!/bin/bash
# Run the chat assistant with WORKING weather (no API key needed!)

echo "Setting up Python environment..."

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -q anthropic requests

echo ""
echo "============================================================"
echo "Starting Claude Chat Assistant with Working Weather..."
echo "============================================================"
echo ""

# Run the chat
python3 chat_no_weather.py
