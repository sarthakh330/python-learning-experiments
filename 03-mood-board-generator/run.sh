#!/bin/bash
# Simple script to run the mood board generator

echo "Setting up Python environment..."

# Activate virtual environment
source venv/bin/activate

# Install dependencies if needed
pip install -q colorama requests

echo ""
echo "============================================================"
echo "Starting Mood Board Generator..."
echo "============================================================"
echo ""

# Run the mood board
python3 mood_board.py
