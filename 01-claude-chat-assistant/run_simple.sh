#!/bin/bash
# Simple script to run the Claude chat assistant (NO WEATHER API NEEDED)

echo "Setting up Python environment..."

# Activate virtual environment
source venv/bin/activate

# Install dependencies if needed
pip install -q anthropic requests

echo ""
echo "============================================================"
echo "Starting Claude Chat Assistant (Simple Version)..."
echo "============================================================"
echo ""

# Run the chat
python3 chat_simple.py
