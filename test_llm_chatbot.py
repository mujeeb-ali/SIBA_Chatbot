"""
Test Chatbot with LLM Fallback
Shows difference between FAQ-only and FAQ+LLM modes
"""

import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from code.chatbot import UniversityChatbot


def test_with_and_without_llm():
    """Test chatbot in both modes"""
    
    print("""
╔══════════════════════════════════════════════════════════════════════╗
║                                                                      ║
║       🤖 FAQ + LLM Fallback Testing                                 ║
║                                                                      ║
║       Testing chatbot with and without LLM support                  ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
    """)
    
    dataset_path = 'data/Chatbot_Dataset_bilingual.csv'
    
    # Test questions - mix of exact, similar, and new
    test_questions = [
        ("Admission kab start hotay hain?", "Exact match - should work in both"),
        ("Mathematics ki fee structure kya hai?", "Similar match - should work well"),
        ("Sukkur IBA mein research facilities kya hain?", "New question - LLM needed"),
        ("Tell me about campus infrastructure", "New question - LLM needed"),
        ("Green Office initiative ke baare mein batao", "Partial info - LLM helpful"),
    ]
    
    print("\n" + "="*70)
    print("INITIALIZING CHATBOTS")
    print("="*70)
    
    # Initialize without LLM
    print("\n🔵 Mode 1: FAQ-Only (No LLM)")
    bot_no_llm = UniversityChatbot(dataset_path, use_llm=False)
    
    # Initialize with LLM
    print("\n🟢 Mode 2: FAQ + LLM Fallback")
    gemini_key = os.getenv('GEMINI_API_KEY')
    
    if not gemini_key:
        print("\n⚠️  WARNING: No GEMINI_API_KEY found in environment!")
        print("💡 Set it with: $env:GEMINI_API_KEY='your-key'")
        print("💡 Get free key: https://makersuite.google.com/app/apikey")
        print("\n📝 Testing with LLM disabled...")
        bot_with_llm = UniversityChatbot(dataset_path, use_llm=False)
    else:
        bot_with_llm = UniversityChatbot(dataset_path, use_llm=True, gemini_api_key=gemini_key)
    
    # Run tests
    print("\n" + "="*70)
    print("RUNNING TESTS")
    print("="*70)
    
    for i, (question, description) in enumerate(test_questions, 1):
        print(f"\n{'='*70}")
        print(f"TEST #{i}")
        print(f"{'='*70}")
        print(f"❓ Question: {question}")
        print(f"📌 Type: {description}")
        
        # FAQ-Only answer
        print(f"\n🔵 FAQ-Only Answer:")
        print("-"*70)
        answer_no_llm = bot_no_llm.get_response(question)
        print(answer_no_llm[:200] + "..." if len(answer_no_llm) > 200 else answer_no_llm)
        
        # FAQ+LLM answer
        print(f"\n🟢 FAQ+LLM Answer:")
        print("-"*70)
        answer_with_llm = bot_with_llm.get_response(question)
        print(answer_with_llm[:200] + "..." if len(answer_with_llm) > 200 else answer_with_llm)
        
        # Comparison
        if answer_no_llm != answer_with_llm:
            print(f"\n✨ LLM provided enhanced answer!")
        else:
            print(f"\n✅ Both answers same (FAQ match was good)")
    
    print("\n" + "="*70)
    print("✅ TESTING COMPLETE!")
    print("="*70)
    
    if not gemini_key:
        print("\n💡 To see LLM in action, set GEMINI_API_KEY and run again!")
        print("   Get free key: https://makersuite.google.com/app/apikey")


def interactive_test():
    """Interactive testing mode"""
    
    print("\n" + "="*70)
    print("💬 INTERACTIVE MODE - Test Unlimited Questions!")
    print("="*70)
    
    dataset_path = 'data/Chatbot_Dataset_bilingual.csv'
    
    # Check for API key
    gemini_key = os.getenv('GEMINI_API_KEY')
    use_llm = bool(gemini_key)
    
    if use_llm:
        print("✅ LLM Enabled (FAQ + Google Gemini)")
    else:
        print("⚠️  LLM Disabled (FAQ-Only mode)")
        print("💡 Set GEMINI_API_KEY to enable LLM")
    
    # Initialize bot
    bot = UniversityChatbot(dataset_path, use_llm=use_llm, gemini_api_key=gemini_key)
    
    print("\nType 'exit' to quit\n")
    
    while True:
        question = input("❓ Your Question: ").strip()
        
        if question.lower() in ['exit', 'quit', 'bye']:
            print("👋 Goodbye!")
            break
        
        if not question:
            continue
        
        print("\n💭 Processing...")
        try:
            answer = bot.get_response(question)
            print(f"\n💬 Answer:\n{answer}\n")
        except Exception as e:
            print(f"❌ Error: {e}\n")


if __name__ == '__main__':
    print("""
    Choose mode:
    1. Compare FAQ vs FAQ+LLM (Recommended)
    2. Interactive testing
    3. Both
    """)
    
    choice = input("Enter choice (1/2/3): ").strip()
    
    if choice == '1':
        test_with_and_without_llm()
    elif choice == '2':
        interactive_test()
    elif choice == '3':
        test_with_and_without_llm()
        interactive_test()
    else:
        print("Invalid choice. Running comparison test...")
        test_with_and_without_llm()
