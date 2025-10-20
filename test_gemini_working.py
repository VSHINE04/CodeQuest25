#!/usr/bin/env python
"""
Test: Verify Gemini AI Suggestions Still Working
"""

import os
import sys
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv('config.env')

print("="*60)
print("TESTING: GEMINI AI SUGGESTIONS")
print("="*60)

# Get API key
api_key = os.getenv('GENAI_API_KEY')
if not api_key:
    print("[FAIL] API key not found in config.env")
    sys.exit(1)

print(f"\n[INFO] API key loaded: {api_key[:10]}...{api_key[-5:]}")

# Configure Gemini
try:
    genai.configure(api_key=api_key)
    print("[PASS] Gemini API configured")
except Exception as e:
    print(f"[FAIL] Failed to configure: {e}")
    sys.exit(1)

# Test with sample questions
test_responses = [1, 1, 1, 0, 0]  # User got 3/5 correct
test_type = "python"
level = "basic"

prompt = f"""Based on these test results for {test_type} {level} level:
- User got {sum(test_responses)}/{len(test_responses)} questions correct
- Accuracy: {100*sum(test_responses)/len(test_responses):.1f}%
- Topics covered: variables, loops, functions, error handling, file operations

Provide:
1. Key strengths
2. Areas to focus on
3. 3-day study plan
4. Quick wins (easy topics to master)
5. Next steps"""

print(f"\n[INFO] Testing with prompt:")
print(f"  Test type: {test_type}")
print(f"  Level: {level}")
print(f"  Score: {sum(test_responses)}/{len(test_responses)}")

# Try different models
models_to_try = [
    'gemini-2.5-flash',
    'gemini-2.0-flash',
    'gemini-pro-latest'
]

for model_name in models_to_try:
    try:
        print(f"\n[INFO] Trying model: {model_name}")
        model = genai.GenerativeModel(model_name)
        response = model.generate_content(prompt)
        
        if response and hasattr(response, 'text') and response.text:
            print(f"[PASS] Using {model_name} model")
            print(f"[PASS] Response length: {len(response.text)} characters")
            print(f"\n[PASS] SUCCESS - Gemini is working!")
            print("\nSAMPLE OUTPUT (first 300 chars):")
            print("-" * 60)
            print(response.text[:300])
            print("-" * 60)
            sys.exit(0)
        else:
            print(f"[FAIL] {model_name}: No response text")
    except Exception as e:
        print(f"[WARN] {model_name} failed: {str(e)[:100]}")
        continue

print("\n[FAIL] All models failed")
sys.exit(1)
