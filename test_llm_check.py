import sys
import os
sys.path.append('code')
from chatbot import UniversityChatbot

print("=" * 80)
print("🔍 LLM FUNCTIONALITY CHECK")
print("=" * 80)

# Test 1: Without API Key (FAQ-only mode)
print("\n📌 TEST 1: WITHOUT API KEY (FAQ-Only Mode)")
print("-" * 80)
bot1 = UniversityChatbot('data/Chatbot_Dataset_bilingual.csv', use_llm=True, gemini_api_key=None)
print(f"LLM Enabled: {bot1.use_llm}")
print(f"Has LLM Object: {hasattr(bot1, 'llm')}")
if hasattr(bot1, 'llm'):
    print(f"LLM Object: {bot1.llm}")

# Test with a completely new question (not in dataset)
print("\n🧪 Testing with NEW question (not in dataset):")
new_question = "Sukkur IBA university ki founder kaun thi aur kab establish hui thi?"
response1 = bot1.get_response(new_question)
print(f"Question: {new_question}")
print(f"Response length: {len(response1)} characters")
print(f"Response preview: {response1[:300]}...")

# Test 2: With dummy API key to see behavior
print("\n\n📌 TEST 2: WITH DUMMY API KEY")
print("-" * 80)
try:
    bot2 = UniversityChatbot('data/Chatbot_Dataset_bilingual.csv', use_llm=True, gemini_api_key="dummy_key_for_testing")
    print(f"LLM Enabled: {bot2.use_llm}")
    print(f"Has LLM Object: {hasattr(bot2, 'llm')}")
    if hasattr(bot2, 'llm'):
        print(f"LLM Object: {bot2.llm}")
except Exception as e:
    print(f"Error with dummy key: {e}")

# Test 3: Check if LLM response generation method exists
print("\n\n📌 TEST 3: CHECK LLM METHODS")
print("-" * 80)
print(f"Has _generate_llm_response method: {hasattr(bot1, '_generate_llm_response')}")
print(f"Has _initialize_llm method: {hasattr(bot1, '_initialize_llm')}")

# Test 4: Try to call LLM directly (will fail without API key but shows if method exists)
print("\n\n📌 TEST 4: TRY CALLING LLM METHOD DIRECTLY")
print("-" * 80)
if hasattr(bot1, '_generate_llm_response'):
    print("✅ _generate_llm_response method exists")
    print("Attempting to call with FAQ context...")
    try:
        # This should fail gracefully without API key
        test_context = "Sukkur IBA is a university in Pakistan"
        llm_response = bot1._generate_llm_response("Test question", test_context)
        print(f"LLM Response: {llm_response}")
    except Exception as e:
        print(f"⚠️ LLM call failed (expected without API key): {e}")
else:
    print("❌ _generate_llm_response method NOT found")

# Test 5: Check actual mode being used
print("\n\n📌 TEST 5: CURRENT MODE ANALYSIS")
print("-" * 80)
print(f"Bot use_llm flag: {bot1.use_llm}")

# Ask a question that's NOT in FAQ to see what happens
print("\nTesting with question definitely NOT in FAQ:")
weird_question = "Sukkur IBA mein alien technology research hoti hai kya?"
response_weird = bot1.get_response(weird_question)
print(f"Question: {weird_question}")
print(f"Response: {response_weird[:200]}...")

# Test 6: Check environment variable
print("\n\n📌 TEST 6: ENVIRONMENT CHECK")
print("-" * 80)
gemini_key = os.getenv('GEMINI_API_KEY')
if gemini_key:
    print(f"✅ GEMINI_API_KEY found in environment: {gemini_key[:10]}...")
else:
    print("❌ GEMINI_API_KEY NOT found in environment")
    print("💡 This is why LLM is disabled!")

print("\n" + "=" * 80)
print("🔍 DIAGNOSIS COMPLETE")
print("=" * 80)
