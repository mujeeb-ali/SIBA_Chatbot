import sys
sys.path.append('code')
from chatbot import UniversityChatbot

print("=" * 80)
print("🤖 TESTING SIBA AI - Enhanced Conversational Chatbot")
print("=" * 80)

# Initialize with LLM
bot = UniversityChatbot('data/Chatbot_Dataset_bilingual.csv', use_llm=True)

test_questions = [
    # University-specific questions
    ("Can I apply in December for BS program?", "University Question"),
    ("Mathematics ki fee kitni hai?", "University Question (Urdu)"),
    
    # General questions (should still answer intelligently)
    ("What is artificial intelligence?", "General Question"),
    ("Tell me about the importance of education", "General Question"),
    ("How can I improve my study habits?", "General Question"),
    
    # Casual/conversational
    ("Hello! How are you?", "Greeting"),
    ("Thanks for your help!", "Appreciation"),
    
    # Off-topic but should handle gracefully
    ("What's the weather today?", "Off-topic"),
    ("Tell me a joke", "Off-topic"),
]

print("\n" + "=" * 80)
print("RUNNING TESTS")
print("=" * 80)

for question, q_type in test_questions:
    print(f"\n📝 Type: {q_type}")
    print(f"❓ Q: {question}")
    print("-" * 80)
    
    try:
        response = bot.get_response(question)
        # Clean response for display
        display_resp = response.replace('<br>', ' | ').replace('<b>', '').replace('</b>', '')
        if len(display_resp) > 300:
            print(f"🤖 A: {display_resp[:300]}...")
        else:
            print(f"🤖 A: {display_resp}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("=" * 80)

print("\n✅ TESTING COMPLETE!")
print("\n💡 Expected Behavior:")
print("   • University questions → Detailed, accurate answers")
print("   • General questions → Intelligent answers (may relate to education)")
print("   • Greetings → Natural, friendly responses")
print("   • Off-topic → Polite redirection or relevant response")
