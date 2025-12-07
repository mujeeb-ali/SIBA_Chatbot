import sys
sys.path.append('code')
from chatbot import UniversityChatbot

print("=" * 80)
print("🧪 TESTING IRRELEVANT/CASUAL QUESTIONS")
print("=" * 80)

# Initialize bot
bot = UniversityChatbot('data/Chatbot_Dataset_bilingual.csv', use_llm=True)

# Test various irrelevant questions
casual_questions = [
    "Hey there, how are you doing?",
    "What's the weather like today?",
    "Tell me a joke",
    "Who is the president of Pakistan?",
    "What is 2 + 2?",
    "Hello! Can you help me?",
    "Assalam o Alaikum",
    "Kya haal hai?",
]

for i, question in enumerate(casual_questions, 1):
    print(f"\n{'='*80}")
    print(f"TEST {i}: {question}")
    print(f"{'='*80}")
    
    response = bot.get_response(question)
    print(f"Response: {response[:300]}...")
    
    # Check if it's trying to redirect to university topics
    if "Sukkur IBA" in response or "university" in response.lower():
        print("✅ Redirects to university topics")
    else:
        print("⚠️  Responds to casual question")

print("\n" + "=" * 80)
print("ANALYSIS COMPLETE")
print("=" * 80)
