#!/usr/bin/env python
"""
Test: Complete Browser Login Flow
Simulates user logging in from browser and being redirected to /test-series
"""

import requests
import json
import time
from http.cookiejar import CookieJar

BASE_URL = "http://127.0.0.1:5000"

# Create a unique test user
test_username = f"browsertest_{int(time.time())}"
test_password = "TestPass123!"

# Use session to maintain cookies across requests (like a browser)
session = requests.Session()
session.cookies = CookieJar()

print("="*60)
print("TESTING: COMPLETE BROWSER LOGIN FLOW")
print("="*60)

# First, create the test user
print(f"\n[SETUP] Creating test user: {test_username}...")
signup_response = session.post(
    f"{BASE_URL}/auth/register",
    json={
        "username": test_username,
        "email": f"{test_username}@test.com",
        "password": test_password,
        "fullname": "Browser Test User"
    },
    timeout=10
)

if signup_response.status_code != 201:
    print(f"Signup failed: {signup_response.text}")
    exit(1)

print(f"User created successfully")

# Test 1: Login
print(f"\n[TEST 1] Logging in as {test_username}...")
login_response = session.post(
    f"{BASE_URL}/auth/login",
    json={"username": test_username, "password": test_password},
    timeout=10
)

print(f"Status: {login_response.status_code}")
print(f"Cookies: {session.cookies}")

if login_response.status_code == 200:
    data = login_response.json()
    if data.get('success'):
        print(f"Login successful for user: {data['user']['username']}")
        print(f"Token received: {data['token'][:20]}...{data['token'][-10:]}")
    else:
        print(f"Login failed: {data.get('message')}")
        exit(1)
else:
    print(f"Login request failed with status {login_response.status_code}")
    print(f"Response: {login_response.text}")
    exit(1)

# Test 2: Now try to access /test-series with the cookies
print("\n[TEST 2] Accessing /test-series with cookies from login...")
series_response = session.get(
    f"{BASE_URL}/test-series",
    timeout=10
)

print(f"Status: {series_response.status_code}")

if series_response.status_code == 200:
    print("[PASS] /test-series accessible with auth cookie!")
    if 'test series' in series_response.text.lower() or 'test_series_dashboard' in series_response.text:
        print("[PASS] Got expected page content")
    else:
        print("[WARN] Page content not as expected")
elif series_response.status_code == 401:
    print("[FAIL] Got 401 - Cookie not working")
    print(f"Response: {series_response.text[:200]}")
else:
    print(f"[WARN] Got unexpected status: {series_response.status_code}")

# Test 3: Access /auth/profile with cookies
print("\n[TEST 3] Accessing /auth/profile with cookies...")
profile_response = session.get(
    f"{BASE_URL}/auth/profile",
    timeout=10
)

print(f"Status: {profile_response.status_code}")

if profile_response.status_code == 200:
    data = profile_response.json()
    if data.get('success'):
        print(f"[PASS] /auth/profile accessible")
        print(f"User: {data['user']['username']}")
    else:
        print(f"[FAIL] {data.get('message')}")
else:
    print(f"[FAIL] Got status {profile_response.status_code}")

print("\n" + "="*60)
print("BROWSER FLOW TEST COMPLETE")
print("="*60)
