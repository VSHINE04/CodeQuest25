#!/usr/bin/env python3
"""
Test Gemini suggestions directly
"""
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv('config.env')
api_key = os.getenv('GENAI_API_KEY')

print("=" * 70)
print("TESTING GEMINI SUGGESTIONS DIRECTLY")
print("=" * 70)

if not api_key:
    print("❌ ERROR: API key not found")
    exit(1)

genai.configure(api_key=api_key)

# Simulate what generate_ai_suggestions() does
performance_text = """
Performance Analysis for JAVA BASIC Test:
- Score: 1/50 (2.0%)
- Correct Answers: 1
- Incorrect Answers: 0
- Test Level: basic

Weak Areas Identified:
- None detected!

❌ Keep practicing! You need 70% to pass. Focus on your weak areas and try again.
"""

test_type = "JAVA"
level = "basic"

prompt = f"""You are an expert AI tutor specializing in {test_type.upper()} programming. A student just completed a test and needs constructive feedback.

PERFORMANCE DATA:
{performance_text}

Please provide personalized, actionable suggestions in this format:

**Key Strengths:**
- [What the student is doing well]
- [Strong understanding areas]

**Areas to Focus On:**
- [Specific weak areas to improve]
- [Why these are important]
- [How to improve]

**Study Plan (Next 3 Days):**
1. [Day 1 - Topic and approach]
2. [Day 2 - Topic and approach]  
3. [Day 3 - Topic and approach]

**Quick Wins:**
- [Easy improvements to make immediately]
- [Simple concepts to solidify]

**Next Steps:**
- If you passed: You can move to the Intermediate level. Study the advanced topics listed above first.
- If you didn't pass: Focus on the areas above and retake when ready.

Be encouraging, specific to their performance, and provide concrete learning recommendations."""

print("\n1. Testing Model Loading...")
try:
    try:
        model = genai.GenerativeModel('gemini-2.5-flash')
        print("   ✅ Using gemini-2.5-flash model")
    except Exception as e:
        print(f"   ⚠️  gemini-2.5-flash failed: {e}")
        try:
            model = genai.GenerativeModel('gemini-2.0-flash')
            print("   ✅ Using gemini-2.0-flash model (fallback 1)")
        except Exception as e2:
            print(f"   ⚠️  gemini-2.0-flash failed: {e2}")
            model = genai.GenerativeModel('gemini-pro-latest')
            print("   ✅ Using gemini-pro-latest model (fallback 2)")
except Exception as e:
    print(f"   ❌ All models failed: {e}")
    exit(1)

print("\n2. Generating Suggestions...")
try:
    response = model.generate_content(prompt)
    print("   ✅ Response received from Gemini")
    
    if response and hasattr(response, 'text') and response.text:
        suggestion_text = response.text
        print(f"\n3. Response Preview (first 300 chars):")
        print(f"   {suggestion_text[:300]}...")
        
        print(f"\n4. Response Full Length: {len(suggestion_text)} characters")
        
        print("\n✅ SUCCESS - Gemini is working!")
        print("\n" + "=" * 70)
        print("FULL RESPONSE:")
        print("=" * 70)
        print(suggestion_text)
    else:
        print(f"   ❌ Response object exists but text is empty")
        print(f"   Response: {response}")
        
except Exception as e:
    print(f"   ❌ ERROR: {e}")
    import traceback
    print(f"\nFull Traceback:\n{traceback.format_exc()}")
