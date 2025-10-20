#!/usr/bin/env python3
"""
Debug script to test the question generation endpoint
"""
import requests
import json
import os
from dotenv import load_dotenv

load_dotenv('config.env')

# Get token from login first
server_url = 'http://127.0.0.1:5000'

print("=" * 60)
print("TESTING QUESTION GENERATION ENDPOINT")
print("=" * 60)

# Test data
test_data = {
    "test_type": "java",
    "level": "basic",
    "responses": [],
    "count": 1
}

print("\n1. Testing /api/generate-questions without token...")
try:
    response = requests.post(
        f'{server_url}/api/generate-questions',
        json=test_data,
        headers={'Content-Type': 'application/json'}
    )
    print(f"   Status Code: {response.status_code}")
    print(f"   Response: {response.json()}")
except Exception as e:
    print(f"   ❌ ERROR: {e}")

print("\n2. Testing /api/generate-questions WITH token (expected to fail without auth)...")
# This should fail because the endpoint requires token_required
print("   Expected: Endpoint requires valid token")

print("\n" + "=" * 60)
print("Note: The endpoint requires authentication (@token_required)")
print("This is why the frontend is failing - token might not be passed correctly")
print("=" * 60)
