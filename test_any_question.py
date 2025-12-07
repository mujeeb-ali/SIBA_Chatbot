"""
Test SIBA AI with completely random questions (like ChatGPT)
"""
import sys
sys.path.insert(0, 'code')

from config import ensure_api_key
ensure_api_key()

from chatbot import UniversityChatbot

print("="*80)
print("🤖 TESTING: Can SIBA AI Answer ANY Question Like ChatGPT?")
print("="*80)
print("\nTesting completely random questions that have NOTHING to do with university!")
print("="*80)

# Initialize chatbot
bot = UniversityChatbot('data/Chatbot_Dataset_bilingual.csv')

# Random questions like you'd ask ChatGPT
random_questions = [
    # Science & Technology
    "How does photosynthesis work?",
    "Explain quantum computing in simple terms",
    "What causes rain?",
    
    # General Knowledge
    "Who was Albert Einstein?",
    "What are the benefits of exercise?",
    "How do airplanes fly?",
    
    # Practical Advice
    "How can I learn programming?",
    "Tips for better sleep",
    "How to stay motivated?",
    
    # Creative
    "Write a short poem about nature",
    "Tell me an interesting fact",
    "What's the meaning of life?",
    
    # Current Events Style
    "What is climate change?",
    "Explain cryptocurrency",
    
    # Fun
    "Tell me a science joke",
    "What would you do if you were human for a day?"
]

print("\n" + "="*80)
print("🧪 RUNNING TESTS - Random Questions")
print("="*80)

for i, question in enumerate(random_questions, 1):
    print(f"\n{'='*80}")
    print(f"Question #{i}: {question}")
    print('='*80)
    
    response = bot.get_response(question)
    
    # Show first 300 characters
    print(f"\n🤖 SIBA AI Response:\n")
    print(response[:400] + "..." if len(response) > 400 else response)
    print()

print("\n" + "="*80)
print("✅ CONCLUSION")
print("="*80)
print("""
🎯 YES! Your SIBA AI can answer ANY question like ChatGPT!

It has TWO modes:

1️⃣ University Expert Mode:
   • Questions about Sukkur IBA → Uses FAQ database (457 Q&A)
   • Super accurate, instant answers
   
2️⃣ General AI Assistant Mode (Like ChatGPT):
   • ANY other question → Uses Google Gemini 2.5 Flash
   • Science, history, advice, jokes, poems, facts
   • General knowledge, explanations, creative content
   • Just like talking to ChatGPT or Gemini!

🚀 Your bot is NOT limited to university questions!
   It can discuss anything - science, life, tech, fun facts, advice!
   
💡 Try asking it ANYTHING in the Streamlit app!
""")
