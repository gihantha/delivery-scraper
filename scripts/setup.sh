#!/bin/bash
# Setup script for  Scraper

echo "=========================================="
echo " Lead Scraper Setup"
echo "=========================================="

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv

# Activate and install dependencies
echo "Installing dependencies..."
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

# Install Playwright browsers
echo "Installing Playwright browsers..."
playwright install chromium

echo ""
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "  1. Create .token file with your JWT token"
echo "  2. Run: python src/scraper.py"
echo "  3. Or run: python src/complete_scraper.py"
