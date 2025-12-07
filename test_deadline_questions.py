import sys
sys.path.append('code')
from chatbot import UniversityChatbot

# Initialize bot
bot = UniversityChatbot('data/Chatbot_Dataset_bilingual.csv', use_llm=True)

print("=" * 80)
print("TESTING ADMISSION DEADLINE QUESTIONS")
print("=" * 80)

test_questions = [
    "Can I apply in December for BS program?",
    "December mein apply kar sakte hain?",
    "What is the last date to apply?",
    "Spring semester ke liye kab apply karein?",
    "Is Spring admission easier than Fall?"
]

for q in test_questions:
    print(f"\n❓ Q: {q}")
    print("-" * 80)
    response = bot.get_response(q)
    print(f"🤖 A: {response[:400]}..." if len(response) > 400 else f"🤖 A: {response}")
    print("=" * 80)
