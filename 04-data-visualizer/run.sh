#!/bin/bash
# Run the data visualizer

echo "Setting up Python environment..."

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -q pandas matplotlib numpy

echo ""
echo "============================================================"
echo "Starting Data Visualizer..."
echo "============================================================"
echo ""

# Run the analyzer
python3 analyze.py
