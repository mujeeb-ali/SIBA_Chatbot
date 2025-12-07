"""
Test improved general question detection
"""
import sys
sys.path.insert(0, 'code')

from config import ensure_api_key
ensure_api_key()

from chatbot import UniversityChatbot

print("="*80)
print("🧪 TESTING: Improved Question Detection")
print("="*80)

bot = UniversityChatbot('data/Chatbot_Dataset_bilingual.csv')

test_cases = [
    ("What is the fee for BS Mathematics?", "University", False),
    ("Can I apply in December?", "University", False),
    ("How can I learn programming?", "General", True),
    ("Tips for better sleep", "General", True),
    ("What is artificial intelligence?", "General", True),
    ("Tell me about climate change", "General", True),
    ("How does photosynthesis work?", "General", True),
    ("What are the benefits of exercise?", "General", True),
    ("Hello! How are you?", "General", True),
    ("Tell me a joke", "General", True),
    ("Who was Albert Einstein?", "General", True),
    ("What is quantum computing?", "General", True),
    ("Tell me about Sukkur IBA scholarships", "University", False),
    ("Explain the admission process", "University", False),
]

print("\n" + "="*80)
print("DETECTION RESULTS")
print("="*80)

correct = 0
total = len(test_cases)

for question, expected_type, should_be_general in test_cases:
    is_general = bot._is_general_question(question)
    answer, score = bot.find_best_match(question)
    
    status = "✅" if is_general == should_be_general else "❌"
    correct += 1 if is_general == should_be_general else 0
    
    print(f"\n{status} Q: {question}")
    print(f"   Expected: {expected_type} | Detected: {'General' if is_general else 'University'}")
    print(f"   FAQ Match Score: {score:.2f}")
    
    if is_general:
        print(f"   → Will use LLM to generate answer")
    elif score > 0.8:
        print(f"   → Will use FAQ database answer")
    elif score > 0.5:
        print(f"   → Will use LLM with FAQ context")
    else:
        print(f"   → Will use LLM with minimal context")

print("\n" + "="*80)
print(f"✅ ACCURACY: {correct}/{total} = {(correct/total)*100:.1f}%")
print("="*80)
print("\n✨ Improvements Made:")
print("   • Better general question detection (50+ patterns)")
print("   • University keyword filtering (prevents false positives)")
print("   • Higher confidence thresholds (0.8 for FAQ, 0.5 for LLM)")
print("   • More patterns: science, health, technology, life advice, etc.")
