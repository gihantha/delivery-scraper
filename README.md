# 🚀 Delivery Lead Scraper

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Playwright](https://img.shields.io/badge/Playwright-1.40-orange.svg)](https://playwright.dev)

> Automated lead discovery tool for delivery services - Find Sri Lankan social media sellers with delivery services

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Adding Sellers](#adding-sellers)
- [API Integration](#api-integration)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

## 🎯 Overview

Delivery Lead Scraper automatically discovers potential social media sellers in Sri Lanka who may need delivery services. It integrates with your Delivery Lead Finder system to automatically add and score leads.

## ✨ Features

- ✅ **Pre-loaded Sri Lankan Sellers** - 8+ sample sellers with real data
- ✅ **Auto-scoring System** - Scores leads 0-7 based on followers and delivery keywords
- ✅ **Social Media URLs** - Stores profile links for easy access
- ✅ **Duplicate Detection** - Prevents adding the same seller twice
- ✅ **Custom Seller Addition** - Add sellers manually via interactive prompts
- ✅ **Playwright Integration** - Ready for automated web scraping (coming soon)

## 📦 Prerequisites

- **Python 3.8+** - [Download](https://python.org/downloads)
- **Lead Backend** - Running on `http://localhost:5000`
- **Lead JWT Token** - Get from browser session storage

## 🔧 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/delivery-scraper.git
cd delivery-scraper
```

### 2. Run Setup Script

Windows:

```bash
scripts\setup.bat
```

Mac/Linux:

```bash
chmod +x scripts/setup.sh
./scripts/setup.sh
```

### 3. Manual Setup (Alternative)

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
playwright install chromium
```

## ⚙️ Configuration

### Get Your JWT Token

Open Delivery Lead Finder in browser (http://localhost:3000)

Login with admin / admin123

Press F12 → Application tab → Session Storage

Copy the value of delivery_token

### Save Your Token

```bash
# Create .token file with your token
echo "your_jwt_token_here" > .token
```

### Environment Variables (Optional)

Create .env file:

```env
LEAD_API_URL=http://localhost:5000/api/sellers
SCRAPER_HEADLESS=true
SEARCH_DELAY_MIN=2
SEARCH_DELAY_MAX=5
```

## 🚀 Usage

### Quick Start

```bash
# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Run the scraper
python src/scraper.py
```

### Using the Run Script (Windows)

```bash
scripts\run_scraper.bat
```

### Import Sample Sellers

Run python src/scraper.py

Select option 1

All sample sellers will be added to Lead

### Add Custom Seller

Run python src/scraper.py

Select option 2

Enter seller details when prompted

## 📁 Project Structure

```text
delivery-scraper/
├── src/
│   ├── scraper.py              # Main scraper with sample data
│   └── complete_scraper.py     # Original simple version
├── scripts/
│   ├── setup.bat               # Windows setup script
│   ├── setup.sh                # Unix setup script
│   └── run_scraper.bat         # Quick run script
├── data/                       # Data storage (future use)
├── logs/                       # Log files (future use)
├── venv/                       # Python virtual environment
├── .token                      # Your JWT token (create this)
├── .env                        # Environment variables
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 📝 Adding Sellers

### Sample Seller Data

The scraper includes 8 pre-configured Sri Lankan sellers:

Name	Platform	Followers	Delivery Keywords
Nimasha Fashion LK	Facebook	12,500	✅ COD, Island wide
StyleHub Colombo	Instagram	8,200	✅ Free delivery, DM
TrendyLK	TikTok	25,000	✅ Same day, COD
GlamZone SL	Instagram	6,800	✅ Island wide, COD
Ceylon Casuals	Facebook	4,500	✅ Free shipping
Colombo Closet	Instagram	15,700	✅ COD, DM
Kandy Kollection	Facebook	3,400	✅ COD
Galle Glam	Instagram	8,900	✅ Island wide

### Adding More Sellers

Edit src/scraper.py and add to the SRI_LANKAN_SELLERS list:

```python
{
    "name": "Your Business Name",
    "platform": "Instagram",
    "followers": 15000,
    "engagementRate": 200.5,
    "contactInfo": "email@example.com | 077-1234567",
    "socialMediaUrl": "https://instagram.com/username",
    "postContent": "Cash on delivery available! DM to order."
}
```

## 🔌 API Integration

The scraper communicates with your Lead backend via REST API:

### Endpoint

```text
POST http://localhost:5000/api/sellers
```

### Headers

```json
{
  "Authorization": "Bearer <your_jwt_token>",
  "Content-Type": "application/json"
}
```

### Request Body

```json
{
  "name": "Business Name",
  "platform": "Instagram",
  "followers": 10000,
  "engagementRate": 150.5,
  "contactInfo": "email@example.com",
  "socialMediaUrl": "https://instagram.com/username",
  "postContent": "Cash on delivery available!"
}
```

### Scoring Logic

The Lead backend automatically calculates scores:

Criteria	Points
Followers > 5,000	+2
Engagement Rate > 100%	+2
Delivery Keywords Found	+3
Maximum Score	7

## 🐛 Troubleshooting

### "No token found" Error

```bash
# Create .token file with your JWT
echo "your_jwt_token_here" > .token
```

### "Module not found" Error

```bash
# Reinstall dependencies
pip install -r requirements.txt
```

### "Connection refused" Error

Make sure Lead backend is running:

```bash
cd ../lead-backend
npm run dev
```

### Playwright Installation Issues

```bash
# Reinstall Playwright
playwright install chromium --force
```

## 📊 Roadmap

- Automated Instagram scraping with Playwright
- Facebook page scraping
- TikTok profile extraction
- Delivery keyword auto-detection
- CSV import/export
- Scheduled scraping (daily/weekly)
- Email notifications for new leads

## 🤝 Contributing

- Fork the repository
- Create a feature branch
- Commit your changes
- Push to the branch
- Open a Pull Request

## 📄 License

MIT License - see LICENSE file for details

## 🙏 Acknowledgments

- Gihantha Kaveen for the lead management system
- Playwright for browser automation
- Sri Lankan seller community

---

Made with ❤️ for Sri Lankan e-commerce

**Report Bug · Request Feature**
