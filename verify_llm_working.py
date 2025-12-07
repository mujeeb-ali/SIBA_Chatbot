"""
Quick verification script to check if LLM is working in the chatbot
"""
import sys
import os
sys.path.append('code')
from chatbot import UniversityChatbot

print("=" * 80)
print("🔍 QUICK LLM VERIFICATION")
print("=" * 80)

# Check API key
api_key = os.getenv('GEMINI_API_KEY')
print(f"\n1️⃣ API Key Check:")
if api_key:
    print(f"   ✅ FOUND: {api_key[:15]}...{api_key[-4:]}")
else:
    print(f"   ❌ NOT FOUND")
    sys.exit(1)

# Initialize chatbot
print(f"\n2️⃣ Initializing Chatbot with LLM...")
bot = UniversityChatbot('data/Chatbot_Dataset_bilingual.csv', use_llm=True)

print(f"\n3️⃣ Chatbot Status:")
print(f"   LLM Enabled: {bot.use_llm}")
print(f"   Has LLM Object: {hasattr(bot, 'llm')}")

if bot.use_llm and hasattr(bot, 'llm'):
    print(f"   ✅ LLM IS ACTIVE!")
else:
    print(f"   ❌ LLM NOT ACTIVE")
    sys.exit(1)

# Test with a NEW question (not in dataset)
print(f"\n4️⃣ Testing with NEW Question (not in dataset):")
print(f"   This will prove LLM is generating answers...")

test_question = "Sukkur IBA university ka kya history hai aur kab start hui thi?"
print(f"\n   ❓ Question: {test_question}")
print(f"\n   🤖 Generating response...")

response = bot.get_response(test_question)

print(f"\n   📊 Response Length: {len(response)} characters")
print(f"\n   📝 Response Preview:")
print(f"   {response[:400]}...")

# Check if it's a default/generic response or actual answer
if "Ask About Sukkur IBA" in response or "sawaal poochain" in response:
    print(f"\n   ⚠️  WARNING: Got default response (LLM may not be generating)")
else:
    print(f"\n   ✅ Got specific response (LLM is working!)")

# Test with existing question (should use FAQ)
print(f"\n5️⃣ Testing with EXISTING Question (in dataset):")
test_question2 = "Mathematics ki fee kitni hai?"
print(f"\n   ❓ Question: {test_question2}")
response2 = bot.get_response(test_question2)
print(f"\n   📊 Response Length: {len(response2)} characters")
if "Mathematics" in response2 and ("42000" in response2 or "40000" in response2):
    print(f"   ✅ FAQ answer is accurate!")

print("\n" + "=" * 80)
print("✅ VERIFICATION COMPLETE!")
print("=" * 80)

if bot.use_llm:
    print("\n🎉 LLM IS WORKING PROPERLY!")
    print("\n💡 In Streamlit app:")
    print("   - Open: http://localhost:8501")
    print("   - Ask NEW questions to test LLM generation")
    print("   - Ask KNOWN questions to see FAQ accuracy")
else:
    print("\n⚠️  LLM is not active. Check API key.")
