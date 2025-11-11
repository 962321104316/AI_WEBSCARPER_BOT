import google.genai as genai
import os
from dotenv import load_dotenv

# Load your API key from .env
load_dotenv()

# Read API key
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("❌ ERROR: GOOGLE_API_KEY not found in .env file!")
else:
    print("✅ API Key Loaded Successfully!")

# Initialize Gemini client
try:
    client = genai.Client(api_key=api_key)
    print("✅ Connected to Gemini successfully!")

    # Try listing models to verify
    print("\nAvailable Models:")
    for model in client.models.list():
        print(" -", model.name)

except Exception as e:
    print(f"❌ Connection Error: {e}")
