"""Quick test to verify Gemini API key works"""
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv('GEMINI_API_KEY')

if not api_key:
    print("[ERROR] GEMINI_API_KEY not found in .env file")
    exit(1)

print("[OK] API Key loaded successfully!")
print(f"[OK] Key starts with: {api_key[:10]}...")

# Test the API
try:
    client = genai.Client(api_key=api_key)

    # Simple test prompt - using stable gemini-2.0-flash
    response = client.models.generate_content(
        model='gemini-2.0-flash',
        contents='Say "Hello, ScholarAI is ready!" if you can read this.'
    )

    print(f"\n[SUCCESS] API Connection Successful!")
    print(f"[RESPONSE] {response.text}")

except Exception as e:
    print(f"\n[ERROR] API Error: {str(e)}")
    exit(1)
