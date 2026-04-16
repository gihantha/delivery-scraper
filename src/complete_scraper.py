#!/usr/bin/env python
import sys
import requests
import os

TOKEN_FILE = ".token"

def get_token():
    try:
        with open(TOKEN_FILE, 'r') as f:
            return f.read().strip()
    except:
        return None

def add_seller(seller_data, token):
    headers = {
        'Authorization': f'Bearer {token}',
        'Content-Type': 'application/json'
    }
    
    try:
        response = requests.post(
            "http://localhost:5000/api/sellers",
            json=seller_data,
            headers=headers,
            timeout=10
        )
        if response.status_code in [200, 201]:
            print(f"Added: {seller_data['name']}")
            return True
        else:
            print(f"Failed: {seller_data['name']} - Status: {response.status_code}")
            return False
    except Exception as e:
        print(f"Error: {e}")
        return False

SELLERS = [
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
    }
]

def main():
    token = get_token()
    if not token:
        print("No token found. Please save token first:")
        print("  echo 'your_token_here' > .token")
        sys.exit(1)
    
    print("Starting Koombiyo Lead Scraper")
    print("-" * 40)
    
    for seller in SELLERS:
        print(f"\nProcessing: {seller['name']}")
        add_seller(seller, token)
    
    print("\n" + "-" * 40)
    print("Scraping completed!")

if __name__ == "__main__":
    main()
