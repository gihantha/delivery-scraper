#!/usr/bin/env python
"""
 Lead Scraper - Enhanced Version
Supports both manual entry and automated scraping
"""

import sys
import os
import json
import time
import random
import requests
from datetime import datetime
from typing import List, Dict, Optional

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv
load_dotenv()

# Configuration
API_URL = os.getenv('LEAD_API_URL', 'http://localhost:5000/api/sellers')
TOKEN_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), '.token')

class KoombiyoAPIClient:
    """Client for Lead API"""
    
    def __init__(self):
        self.token = self._get_token()
        self.headers = {
            'Authorization': f'Bearer {self.token}',
            'Content-Type': 'application/json'
        }
    
    def _get_token(self) -> str:
        """Get API token from file"""
        try:
            with open(TOKEN_FILE, 'r') as f:
                return f.read().strip()
        except:
            raise Exception(f"No token found at {TOKEN_FILE}")
    
    def add_seller(self, seller_data: Dict) -> bool:
        """Add a seller to Koombiyo"""
        try:
            response = requests.post(API_URL, json=seller_data, headers=self.headers, timeout=10)
            if response.status_code in [200, 201]:
                print(f"  ✅ Added: {seller_data['name']}")
                return True
            elif response.status_code == 400:
                print(f"  ⚠️ Already exists: {seller_data['name']}")
                return False
            else:
                print(f"  ❌ Failed: {seller_data['name']} (Status: {response.status_code})")
                return False
        except Exception as e:
            print(f"  ❌ Error: {e}")
            return False
    
    def check_exists(self, name: str) -> bool:
        """Check if seller already exists"""
        try:
            response = requests.get(
                API_URL,
                headers=self.headers,
                params={'search': name, 'limit': 1},
                timeout=10
            )
            if response.status_code == 200:
                data = response.json()
                sellers = data.get('data', [])
                return any(s['name'].lower() == name.lower() for s in sellers)
        except:
            pass
        return False

# Sample Sri Lankan sellers database
SRI_LANKAN_SELLERS = [
    {
        "name": "Nimasha Fashion LK",
        "platform": "Facebook",
        "followers": 12500,
        "engagementRate": 245.5,
        "contactInfo": "nimasha@gmail.com | 077-1234567",
        "socialMediaUrl": "https://facebook.com/nimashafashion",
        "postContent": "Cash on delivery island wide. Inbox to order now."
    },
    {
        "name": "StyleHub Colombo",
        "platform": "Instagram",
        "followers": 8200,
        "engagementRate": 180.3,
        "contactInfo": "stylehub.cmb@gmail.com",
        "socialMediaUrl": "https://instagram.com/stylehub",
        "postContent": "Free delivery on all orders over Rs.5000. DM to buy now."
    },
    {
        "name": "TrendyLK",
        "platform": "TikTok",
        "followers": 25000,
        "engagementRate": 520,
        "contactInfo": "trendylk@hotmail.com | 071-9876543",
        "socialMediaUrl": "https://tiktok.com/@trendylk",
        "postContent": "Same day delivery in Colombo. COD available."
    },
    {
        "name": "GlamZone SL",
        "platform": "Instagram",
        "followers": 6800,
        "engagementRate": 150.75,
        "contactInfo": "glamzone.sl@gmail.com | 076-5551234",
        "socialMediaUrl": "https://instagram.com/glamzonesl",
        "postContent": "Island wide delivery available. Cash on delivery accepted."
    },
    {
        "name": "Ceylon Casuals",
        "platform": "Facebook",
        "followers": 4500,
        "engagementRate": 95.2,
        "contactInfo": "ceyloncasuals@outlook.com",
        "socialMediaUrl": "https://facebook.com/ceyloncasuals",
        "postContent": "Free shipping island wide on orders over Rs.3000."
    },
    {
        "name": "Colombo Closet",
        "platform": "Instagram",
        "followers": 15700,
        "engagementRate": 210.5,
        "contactInfo": "colombocloset@gmail.com | 077-8881234",
        "socialMediaUrl": "https://instagram.com/colombocloset",
        "postContent": "Cash on delivery available in Colombo. DM to order!"
    },
    {
        "name": "Kandy Kollection",
        "platform": "Facebook",
        "followers": 3400,
        "engagementRate": 78.3,
        "contactInfo": "kandycollection@gmail.com",
        "socialMediaUrl": "https://facebook.com/kandycollection",
        "postContent": "Delivery to Kandy. COD available!"
    },
    {
        "name": "Galle Glam",
        "platform": "Instagram",
        "followers": 8900,
        "engagementRate": 165.8,
        "contactInfo": "galleglam@yahoo.com",
        "socialMediaUrl": "https://instagram.com/galleglam",
        "postContent": "Island wide delivery available. Shop now!"
    }
]

def add_sample_sellers():
    """Add all sample sellers to Koombiyo"""
    client = KoombiyoAPIClient()
    
    print("=" * 60)
    print("Koombiyo Lead Scraper - Sample Data Importer")
    print("=" * 60)
    print(f"API URL: {API_URL}")
    print("-" * 60)
    
    added = 0
    skipped = 0
    
    for seller in SRI_LANKAN_SELLERS:
        print(f"\n��� Processing: {seller['name']}")
        print(f"   Platform: {seller['platform']}")
        print(f"   Followers: {seller['followers']:,}")
        
        if client.add_seller(seller):
            added += 1
        else:
            skipped += 1
    
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"✅ Added: {added}")
    print(f"⚠️ Skipped (already exist): {skipped}")
    print(f"��� Total in database: {len(SRI_LANKAN_SELLERS)}")
    print("=" * 60)
    
    return added

def add_custom_seller():
    """Interactive custom seller addition"""
    print("\n" + "=" * 60)
    print("Add Custom Seller")
    print("=" * 60)
    
    name = input("Business name: ").strip()
    if not name:
        print("❌ Name required")
        return
    
    platform = input("Platform (Facebook/Instagram/TikTok): ").strip() or "Instagram"
    followers = int(input("Followers count: ") or 0)
    engagement = float(input("Engagement rate (%): ") or 0)
    contact = input("Contact info: ").strip()
    url = input("Social media URL: ").strip()
    post = input("Sample post content: ").strip()
    
    seller = {
        "name": name,
        "platform": platform,
        "followers": followers,
        "engagementRate": engagement,
        "contactInfo": contact,
        "socialMediaUrl": url,
        "postContent": post
    }
    
    client = KoombiyoAPIClient()
    if client.add_seller(seller):
        print(f"\n✅ Successfully added {name}!")
    else:
        print(f"\n❌ Failed to add {name}")

def main():
    print("\n" + "=" * 60)
    print("Koombiyo Lead Scraper v2.0")
    print("=" * 60)
    print("\nOptions:")
    print("  1. Import sample Sri Lankan sellers")
    print("  2. Add a custom seller manually")
    print("  3. Exit")
    
    choice = input("\nEnter choice (1-3): ").strip()
    
    if choice == '1':
        add_sample_sellers()
    elif choice == '2':
        add_custom_seller()
    else:
        print("Goodbye!")

if __name__ == "__main__":
    main()
