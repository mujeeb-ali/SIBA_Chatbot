"""
Test to show which answers come from FAQ database vs LLM generation
"""
import sys
sys.path.insert(0, 'code')

from config import ensure_api_key
ensure_api_key()

from chatbot import UniversityChatbot

print("="*80)
print("🔍 TESTING: Answer Source Detection (FAQ vs LLM Generated)")
print("="*80)

# Initialize chatbot
bot = UniversityChatbot('data/Chatbot_Dataset_bilingual.csv')

test_questions = [
    # University questions (should find in FAQ database)
    ("What is the fee for BS Mathematics?", "FAQ Database"),
    ("Can I apply in December?", "FAQ Database"),
    ("Tell me about scholarships", "FAQ Database"),
    
    # General questions (LLM generates on the fly)
    ("How can I improve my study habits?", "LLM Generated"),
    ("What is artificial intelligence?", "LLM Generated"),
    ("Tell me about the importance of education", "LLM Generated"),
    
    # Casual (LLM generates)
    ("Hello! How are you?", "LLM Generated"),
    ("Tell me a joke", "LLM Generated"),
]

print("\n" + "="*80)
print("RUNNING TESTS")
print("="*80)

for question, expected_source in test_questions:
    print(f"\n📝 Question: {question}")
    print(f"💡 Expected Source: {expected_source}")
    print("-"*80)
    
    # Check if it matches FAQ
    answer, score = bot.find_best_match(question)
    
    if score > 0.7:
        print(f"✅ Source: FAQ DATABASE (Confidence: {score:.2%})")
        print(f"📄 Pre-fed Answer Found: {answer[:100]}...")
    elif bot._is_general_question(question):
        print(f"🤖 Source: LLM GENERATED (Detected as general question)")
        print(f"🧠 Gemini will generate answer on the fly")
    elif score > 0.4:
        print(f"🔄 Source: FAQ + LLM ENHANCED (Confidence: {score:.2%})")
        print(f"📄 Found similar answer, LLM will enhance it")
    else:
        print(f"🤖 Source: LLM GENERATED (No FAQ match, confidence: {score:.2%})")
        print(f"🧠 Gemini will generate completely new answer")
    
    print()

print("\n" + "="*80)
print("✅ SUMMARY")
print("="*80)
print("""
📚 FAQ Database (457 Q&A):
   • Pre-fed university-specific answers
   • Fast, accurate for common questions
   • Covers: fees, admissions, scholarships, programs, facilities

🤖 LLM Generation (Google Gemini):
   • Generates answers on the fly for ANY question
   • General knowledge, study tips, AI, education
   • Casual conversation, greetings, jokes
   • Questions not in database

🔄 Hybrid Approach:
   • University questions → FAQ database (instant)
   • General questions → LLM generates (intelligent)
   • New questions → LLM with context (smart)
""")
