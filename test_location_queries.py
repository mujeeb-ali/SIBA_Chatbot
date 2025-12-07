import sys
sys.path.append('code')
from chatbot import UniversityChatbot

# Initialize chatbot
bot = UniversityChatbot('data/Chatbot_Dataset_bilingual.csv')

# Test location-based queries
test_queries = [
    "Ground kahan hai?",
    "Where is admission office?",
    "Campus ki infrastructure batao",
    "How to apply step by step?",
    "Documents online submit kar sakte hain?",
    "Library kahan hai?",
    "Cafeteria kahan hai?",
    "Airport se university kaise jayen?"
]

print("=" * 70)
print("🧪 TESTING LOCATION & INFRASTRUCTURE QUERIES")
print("=" * 70)

for query in test_queries:
    print(f"\n❓ Query: {query}")
    print("-" * 70)
    response = bot.get_response(query)
    print(f"🤖 Response: {response[:200]}..." if len(response) > 200 else f"🤖 Response: {response}")
    print("=" * 70)
