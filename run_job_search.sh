#!/bin/bash

# Simple script to run the job scraper
# Just double-click this file or run: ./run_job_search.sh

cd "$(dirname "$0")"

# Activate virtual environment
source venv/bin/activate

# Run the scraper
python3 catering_sales_job_finder.py

# Keep window open to see results
echo ""
echo "Press Enter to close..."
read
