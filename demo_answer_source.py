"""
Demonstrate which answers come from FAQ database vs LLM generation
"""
import sys
sys.path.insert(0, 'code')

from config import ensure_api_key
ensure_api_key()

from chatbot import UniversityChatbot

print("="*80)
print("🔍 ANSWER SOURCE DEMONSTRATION")
print("="*80)
print("\nShowing whether answers come from:")
print("  📚 FAQ Database (457 pre-fed Q&A)")
print("  🤖 LLM Generation (Google Gemini - generates on the fly)")
print("="*80)

# Initialize chatbot
bot = UniversityChatbot('data/Chatbot_Dataset_bilingual.csv')

test_cases = [
    {
        "category": "📚 UNIVERSITY QUESTIONS (From FAQ Database)",
        "questions": [
            "What is the fee for BS Mathematics?",
            "Can I apply in December?",
            "Tell me about scholarships"
        ]
    },
    {
        "category": "🤖 GENERAL QUESTIONS (LLM Generates)",
        "questions": [
            "How can I improve my study habits?",
            "What is artificial intelligence?",
            "Tell me about the importance of education"
        ]
    },
    {
        "category": "💬 CASUAL CONVERSATION (LLM Generates)",
        "questions": [
            "Hello! How are you?",
            "Tell me a joke"
        ]
    }
]

for test_category in test_cases:
    print(f"\n{'='*80}")
    print(f"{test_category['category']}")
    print('='*80)
    
    for question in test_category['questions']:
        print(f"\n❓ Q: {question}")
        print("-"*80)
        
        # Check detection
        is_general = bot._is_general_question(question)
        answer, faq_score = bot.find_best_match(question)
        
        if is_general:
            print("🎯 Detection: GENERAL QUESTION")
            print("📍 Answer Source: LLM GENERATES ON THE FLY")
            print("🧠 Uses: Google Gemini 2.5 Flash")
            print("💡 Knowledge: General world knowledge + conversational AI")
        elif faq_score > 0.7:
            print("🎯 Detection: UNIVERSITY QUESTION")
            print("📍 Answer Source: FAQ DATABASE")
            print(f"✅ Confidence: {faq_score:.1%}")
            print("💾 Pre-fed answer from dataset")
        elif faq_score > 0.4:
            print("🎯 Detection: PARTIAL MATCH")
            print("📍 Answer Source: FAQ + LLM ENHANCEMENT")
            print(f"⚠️ Confidence: {faq_score:.1%}")
            print("🔄 Uses FAQ context + LLM to improve answer")
        else:
            print("🎯 Detection: NEW/UNKNOWN QUESTION")
            print("📍 Answer Source: LLM GENERATES WITH CONTEXT")
            print(f"❌ FAQ Confidence: {faq_score:.1%} (too low)")
            print("🤖 LLM will generate using available context")
        
        # Get actual response
        response = bot.get_response(question)
        print(f"\n🤖 Response Preview: {response[:150]}...")

print("\n" + "="*80)
print("📊 SUMMARY: How SIBA AI Works")
print("="*80)
print("""
🔄 HYBRID SYSTEM:

1️⃣ FAQ Database (457 Q&A) - PRE-FED ANSWERS
   ✅ What: University-specific questions
   ✅ Examples: fees, admissions, scholarships, programs, hostels
   ✅ How: Instant retrieval from CSV database
   ✅ Speed: Very fast (milliseconds)

2️⃣ Google Gemini 2.5 Flash - GENERATES ANSWERS
   ✅ What: General knowledge questions
   ✅ Examples: study tips, AI concepts, education importance
   ✅ How: AI generates unique answers for each question
   ✅ Speed: Fast (1-2 seconds)

3️⃣ Smart Detection:
   • "How can I improve my study habits?" → LLM generates naturally ✓
   • "What is the fee for BS Math?" → FAQ database ✓
   • "Tell me a joke" → LLM generates ✓

🎯 Result: SIBA AI can answer BOTH university questions AND general questions!
""")
