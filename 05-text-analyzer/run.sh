#!/bin/bash
# Run the text analyzer

echo "Setting up Python environment..."

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -q matplotlib wordcloud numpy

echo ""
echo "============================================================"
echo "Starting Text Analyzer..."
echo "============================================================"
echo ""

# Run the analyzer
python3 analyzer.py
