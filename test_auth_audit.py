#!/usr/bin/env python
"""
Comprehensive Authentication Audit for CodeQuest
Tests the entire authentication flow: signup, login, token generation, and protected routes
"""

import os
import sys
import json
import time
import requests
from datetime import datetime

# Configuration
BASE_URL = "http://127.0.0.1:5000"
TEST_USERNAME = f"testuser_{int(time.time())}"
TEST_EMAIL = f"testuser_{int(time.time())}@example.com"
TEST_PASSWORD = "TestPassword123!"
TEST_FULLNAME = "Test User"

# Color codes for output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'
BOLD = '\033[1m'

def print_header(title):
    """Print a formatted header"""
    print(f"\n{BLUE}{BOLD}{'='*60}{RESET}")
    print(f"{BLUE}{BOLD}{title:^60}{RESET}")
    print(f"{BLUE}{BOLD}{'='*60}{RESET}\n")

def print_success(message):
    """Print success message"""
    print(f"{GREEN}[PASS] {message}{RESET}")

def print_error(message):
    """Print error message"""
    print(f"{RED}[FAIL] {message}{RESET}")

def print_info(message):
    """Print info message"""
    print(f"{BLUE}[INFO] {message}{RESET}")

def print_warning(message):
    """Print warning message"""
    print(f"{YELLOW}[WARN] {message}{RESET}")

def test_1_signup():
    """Test 1: User Signup"""
    print_header("TEST 1: USER SIGNUP")
    
    payload = {
        'username': TEST_USERNAME,
        'email': TEST_EMAIL,
        'password': TEST_PASSWORD,
        'fullname': TEST_FULLNAME
    }
    
    print_info(f"Creating new user: {TEST_USERNAME}")
    print_info(f"Email: {TEST_EMAIL}")
    
    try:
        response = requests.post(
            f"{BASE_URL}/auth/register",
            json=payload,
            timeout=10
        )
        
        print_info(f"Response Status: {response.status_code}")
        print_info(f"Response Body: {json.dumps(response.json(), indent=2)}")
        
        if response.status_code == 201:
            data = response.json()
            if data.get('success'):
                print_success("User signup successful!")
                print_success(f"User ID: {data['user']['id']}")
                return True, data
            else:
                print_error(f"Signup failed: {data.get('message')}")
                return False, None
        else:
            print_error(f"Signup failed with status {response.status_code}")
            return False, None
            
    except Exception as e:
        print_error(f"Signup request failed: {str(e)}")
        return False, None

def test_2_login():
    """Test 2: User Login & Token Generation"""
    print_header("TEST 2: USER LOGIN & TOKEN GENERATION")
    
    payload = {
        'username': TEST_USERNAME,
        'password': TEST_PASSWORD
    }
    
    print_info(f"Attempting to login as: {TEST_USERNAME}")
    
    try:
        response = requests.post(
            f"{BASE_URL}/auth/login",
            json=payload,
            timeout=10
        )
        
        print_info(f"Response Status: {response.status_code}")
        data = response.json()
        print_info(f"Response Body: {json.dumps(data, indent=2)}")
        
        if response.status_code == 200 and data.get('success'):
            print_success("Login successful!")
            
            # Check if token is present
            if 'token' in data:
                token = data['token']
                print_success(f"Token received: {token[:20]}...{token[-10:]}")
                print_info(f"Token length: {len(token)} characters")
                return True, token, data['user']
            else:
                print_error("NO TOKEN IN LOGIN RESPONSE!")
                print_error("The login endpoint did not return a token")
                return False, None, None
        else:
            print_error(f"Login failed: {data.get('message')}")
            return False, None, None
            
    except Exception as e:
        print_error(f"Login request failed: {str(e)}")
        return False, None, None

def test_3_token_verification(token):
    """Test 3: Token Verification"""
    print_header("TEST 3: TOKEN VERIFICATION")
    
    print_info(f"Testing token verification endpoint")
    print_info(f"Token: {token[:20]}...{token[-10:]}")
    
    headers = {
        'Authorization': f'Bearer {token}',
        'Content-Type': 'application/json'
    }
    
    try:
        response = requests.post(
            f"{BASE_URL}/auth/verify",
            headers=headers,
            timeout=10
        )
        
        print_info(f"Response Status: {response.status_code}")
        data = response.json()
        print_info(f"Response Body: {json.dumps(data, indent=2)}")
        
        if response.status_code == 200 and data.get('success'):
            print_success("Token verification successful!")
            return True
        else:
            print_error(f"Token verification failed: {data.get('message')}")
            return False
            
    except Exception as e:
        print_error(f"Token verification request failed: {str(e)}")
        return False

def test_4_protected_route(token):
    """Test 4: Access Protected Route (/auth/profile)"""
    print_header("TEST 4: PROTECTED ROUTE ACCESS (/auth/profile)")
    
    print_info(f"Accessing protected route: /auth/profile")
    
    headers = {
        'Authorization': f'Bearer {token}',
        'Content-Type': 'application/json'
    }
    
    try:
        response = requests.get(
            f"{BASE_URL}/auth/profile",
            headers=headers,
            timeout=10
        )
        
        print_info(f"Response Status: {response.status_code}")
        data = response.json()
        
        # Don't print entire response if too large
        if len(json.dumps(data)) > 500:
            print_info(f"Response Body (truncated): {json.dumps(data, indent=2)[:500]}...")
        else:
            print_info(f"Response Body: {json.dumps(data, indent=2)}")
        
        if response.status_code == 200 and data.get('success'):
            print_success("Protected route accessed successfully!")
            return True
        else:
            print_error(f"Protected route access failed: {data.get('message')}")
            return False
            
    except Exception as e:
        print_error(f"Protected route request failed: {str(e)}")
        return False

def test_5_test_series_route(token):
    """Test 5: Access /test-series Route"""
    print_header("TEST 5: PROTECTED ROUTE ACCESS (/test-series)")
    
    print_info(f"Accessing protected route: /test-series")
    
    headers = {
        'Authorization': f'Bearer {token}',
    }
    
    try:
        response = requests.get(
            f"{BASE_URL}/test-series",
            headers=headers,
            timeout=10
        )
        
        print_info(f"Response Status: {response.status_code}")
        
        # Check if we got HTML (200) or an error (401, 403, etc)
        if response.status_code == 200:
            print_success("/test-series route accessible with valid token")
            if 'test series' in response.text.lower() or 'test_series_dashboard' in response.text:
                print_success("Got expected test series page content")
            return True
        elif response.status_code == 401:
            print_error("401 Unauthorized - Token not accepted by route")
            return False
        elif response.status_code == 403:
            print_error("403 Forbidden - Access denied")
            return False
        else:
            print_warning(f"Got unexpected status code: {response.status_code}")
            return False
            
    except Exception as e:
        print_error(f"Request failed: {str(e)}")
        return False

def test_6_without_token():
    """Test 6: Access Protected Route WITHOUT Token"""
    print_header("TEST 6: PROTECTED ROUTE WITHOUT TOKEN (Should fail)")
    
    print_info(f"Attempting to access /auth/profile WITHOUT token")
    
    try:
        response = requests.get(
            f"{BASE_URL}/auth/profile",
            timeout=10
        )
        
        print_info(f"Response Status: {response.status_code}")
        
        if response.status_code == 401:
            print_success("Correctly rejected request without token (401)")
            return True
        else:
            print_warning(f"Expected 401, got {response.status_code}")
            return False
            
    except Exception as e:
        print_error(f"Request failed: {str(e)}")
        return False

def test_7_invalid_token():
    """Test 7: Access Protected Route with INVALID Token"""
    print_header("TEST 7: PROTECTED ROUTE WITH INVALID TOKEN (Should fail)")
    
    invalid_token = "invalid.token.here"
    print_info(f"Attempting to access /auth/profile with invalid token")
    
    headers = {
        'Authorization': f'Bearer {invalid_token}',
    }
    
    try:
        response = requests.get(
            f"{BASE_URL}/auth/profile",
            headers=headers,
            timeout=10
        )
        
        print_info(f"Response Status: {response.status_code}")
        
        if response.status_code == 401:
            print_success("Correctly rejected request with invalid token (401)")
            return True
        else:
            print_warning(f"Expected 401, got {response.status_code}")
            return False
            
    except Exception as e:
        print_error(f"Request failed: {str(e)}")
        return False

def check_server():
    """Check if server is running"""
    print_header("PRELIMINARY CHECK: SERVER STATUS")
    
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            print_success(f"Server is running on {BASE_URL}")
            return True
    except:
        pass
    
    print_error(f"Server is not responding on {BASE_URL}")
    print_info("Make sure Flask server is running: python run.py")
    return False

def main():
    """Run all authentication tests"""
    print(f"{BOLD}{BLUE}CodeQuest Authentication Audit{RESET}")
    print(f"{BLUE}Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}{RESET}")
    
    # Check server
    if not check_server():
        print_error("Cannot proceed without server running")
        return False
    
    results = {}
    
    # Test 1: Signup
    success, signup_data = test_1_signup()
    results['signup'] = success
    if not success:
        print_error("Signup failed, cannot continue other tests")
        return False
    
    # Test 2: Login
    success, token, user_data = test_2_login()
    results['login'] = success
    if not success:
        print_error("Login failed, cannot continue with token tests")
        return False
    
    # Test 3: Token Verification
    results['token_verification'] = test_3_token_verification(token)
    
    # Test 4: Protected Route (Profile)
    results['profile_route'] = test_4_protected_route(token)
    
    # Test 5: Test Series Route
    results['test_series_route'] = test_5_test_series_route(token)
    
    # Test 6: Without Token
    results['without_token'] = test_6_without_token()
    
    # Test 7: Invalid Token
    results['invalid_token'] = test_7_invalid_token()
    
    # Print summary
    print_header("TEST SUMMARY")
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for test_name, result in results.items():
        status = f"{GREEN}PASSED{RESET}" if result else f"{RED}FAILED{RESET}"
        print(f"  • {test_name.replace('_', ' ').title()}: {status}")
    
    print(f"\n{BOLD}Total: {passed}/{total} tests passed{RESET}")
    
    if passed == total:
        print_success("\nAll authentication tests passed!")
        return True
    else:
        print_error(f"\n{total - passed} test(s) failed")
        return False

if __name__ == '__main__':
    main()
