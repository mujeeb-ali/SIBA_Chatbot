"""Helper to load API key from environment safely."""
import os
import sys
from pathlib import Path

def load_api_key():
    """Load GEMINI_API_KEY from environment. Returns None if not found."""
    key = os.getenv('GEMINI_API_KEY')
    if not key:
        print("⚠️  WARNING: GEMINI_API_KEY not set in environment!")
        print("💡 Set it with:")
        print("   PowerShell: $env:GEMINI_API_KEY = 'your-key-here'")
        print("   Linux/Mac: export GEMINI_API_KEY='your-key-here'")
        print("   Or create a .env file (see .env.example)")
    return key

def ensure_api_key():
    """Load API key and exit if not found."""
    key = load_api_key()
    if not key:
        sys.exit(1)
    return key
