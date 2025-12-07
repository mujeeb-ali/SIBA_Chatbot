"""
TEST LLM WITH API KEY

Instructions:
1. First set your API key:
   $env:GEMINI_API_KEY = "your-actual-api-key-here"

2. Then run this file:
   .venv\Scripts\python.exe test_llm_with_key.py
"""

import sys
import os
sys.path.append('code')
from chatbot import UniversityChatbot

print("=" * 80)
print("🧪 TESTING LLM WITH API KEY")
print("=" * 80)

# Check if API key is set
api_key = os.getenv('GEMINI_API_KEY')
if not api_key:
    print("\n❌ ERROR: GEMINI_API_KEY not found!")
    print("\n📌 Please set API key first:")
    print('   $env:GEMINI_API_KEY = "your-api-key-here"')
    print("\n💡 Get free key from: https://aistudio.google.com/app/apikey")
    sys.exit(1)

print(f"\n✅ API Key found: {api_key[:10]}...")

# Initialize chatbot with LLM
print("\n📌 Initializing chatbot with LLM enabled...")
bot = UniversityChatbot('data/Chatbot_Dataset_bilingual.csv', use_llm=True)

print(f"\n✅ Chatbot initialized!")
print(f"   LLM Enabled: {bot.use_llm}")
print(f"   Has LLM Object: {hasattr(bot, 'llm')}")

# Test questions
test_questions = [
    # Question NOT in dataset - will use LLM
    {
        "q": "Sukkur IBA university ki founding year kya hai aur founder kaun tha?",
        "type": "NEW (Not in dataset - LLM will generate)"
    },
    # Question IN dataset - will use FAQ
    {
        "q": "Mathematics program ki fee structure kya hai?",
        "type": "EXISTING (In dataset - FAQ will answer)"
    },
    # Another new question
    {
        "q": "IBA Sukkur mein research opportunities kya hain PhD students ke liye?",
        "type": "NEW (Not in dataset - LLM will generate)"
    },
    # Existing question
    {
        "q": "Scholarship kaise milti hai?",
        "type": "EXISTING (In dataset - FAQ will answer)"
    }
]

print("\n" + "=" * 80)
print("🧪 RUNNING TESTS")
print("=" * 80)

for i, test in enumerate(test_questions, 1):
    print(f"\n📝 TEST {i}: {test['type']}")
    print("-" * 80)
    print(f"❓ Question: {test['q']}")
    print()
    
    try:
        response = bot.get_response(test['q'])
        print(f"🤖 Response ({len(response)} chars):")
        print(response[:400] + "..." if len(response) > 400 else response)
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("-" * 80)

print("\n" + "=" * 80)
print("✅ LLM TEST COMPLETE!")
print("=" * 80)
print("\n💡 If LLM is working properly:")
print("   • NEW questions should get detailed generated answers")
print("   • EXISTING questions should get accurate FAQ answers")
print("   • No error messages should appear")
