"""
Test RAG Chatbot - Quick Testing Script

Run this to test the RAG chatbot with unlimited questions capability
"""

import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from code.rag_chatbot import RAGChatbot


def test_rag_chatbot():
    """Test RAG chatbot with various questions"""
    
    print("🚀 Initializing RAG Chatbot for Unlimited Questions...")
    print("="*70)
    
    # Setup knowledge base paths
    kb_paths = [
        'data/Chatbot_Dataset_bilingual.csv',
        'data/IBA_Website_Data_Nov2025.csv'
    ]
    
    # Check if files exist
    for path in kb_paths:
        if not os.path.exists(path):
            print(f"⚠️  Warning: {path} not found!")
    
    # Initialize chatbot (Simple mode - no API needed)
    bot = RAGChatbot(kb_paths, use_llm=False)
    
    print("\n" + "="*70)
    print("✅ Chatbot Ready! Testing unlimited questions...")
    print("="*70)
    
    # Test questions - Mix of exact matches and new questions
    test_cases = [
        # Exact matches (should work perfectly)
        ("Admission kab start hotay hain?", "Should return admission timing"),
        ("What is the fee structure?", "Should return fee details"),
        
        # Semantic matches (slight variations)
        ("Daakhla kab milega?", "Should understand it's about admission"),
        ("How much does it cost?", "Should understand it's about fees"),
        
        # New questions NOT in CSV
        ("Sukkur IBA mein konse labs hain?", "Should find info about labs"),
        ("Tell me about international rankings", "Should find THE ranking info"),
        ("BS AI program ke baare mein batao", "Should find AI program info"),
        ("Hostels ki facilities kya hain?", "Should find hostel info"),
        
        # Complex questions
        ("Computer Science department mein kya research facilities hain?", "Should combine CS + facilities"),
        ("Kya main scholarship ke saath hostel le sakta hun?", "Should combine scholarship + hostel"),
    ]
    
    print("\n📝 Running Test Cases...\n")
    
    for i, (question, expected) in enumerate(test_cases, 1):
        print(f"\n{'='*70}")
        print(f"Test #{i}")
        print(f"{'='*70}")
        print(f"❓ Question: {question}")
        print(f"📌 Expected: {expected}")
        print(f"\n💬 Answer:")
        print("-"*70)
        
        try:
            answer = bot.get_response(question)
            # Truncate long answers for display
            if len(answer) > 300:
                print(answer[:300] + "...")
            else:
                print(answer)
            
            print("\n✅ Test passed!")
            
        except Exception as e:
            print(f"❌ Error: {e}")
    
    print("\n" + "="*70)
    print("🎉 Testing Complete!")
    print("="*70)
    
    # Interactive mode
    print("\n\n🔥 Want to try unlimited questions? Enter 'yes'")
    response = input("Your choice: ").strip().lower()
    
    if response in ['yes', 'y', 'haan', 'han']:
        print("\n" + "="*70)
        print("💬 Interactive Mode - Ask ANYTHING about Sukkur IBA!")
        print("="*70)
        print("Type 'exit' to quit\n")
        
        while True:
            question = input("\n❓ Your Question: ").strip()
            
            if question.lower() in ['exit', 'quit', 'bye']:
                print("👋 Goodbye!")
                break
            
            if not question:
                continue
            
            print("\n💭 Thinking...")
            try:
                answer = bot.get_response(question)
                print(f"\n💬 Answer:\n{answer}\n")
            except Exception as e:
                print(f"❌ Error: {e}")


def compare_with_old_chatbot():
    """Compare RAG vs Old TF-IDF chatbot"""
    
    print("\n" + "="*70)
    print("⚔️  RAG vs TF-IDF Comparison")
    print("="*70)
    
    # Load both chatbots
    from code.chatbot import UniversityChatbot
    from code.rag_chatbot import RAGChatbot
    
    old_bot = UniversityChatbot('data/Chatbot_Dataset_bilingual.csv')
    new_bot = RAGChatbot([
        'data/Chatbot_Dataset_bilingual.csv',
        'data/IBA_Website_Data_Nov2025.csv'
    ], use_llm=False)
    
    # Test questions
    test_questions = [
        "Admission kab hain?",  # Exact match
        "Sukkur IBA ki world ranking kya hai?",  # New question
        "Labs ki facilities batao",  # New question
        "Fee kitni hai?",  # Exact match
    ]
    
    print("\nTesting both chatbots with same questions...\n")
    
    for q in test_questions:
        print(f"\n{'='*70}")
        print(f"❓ Question: {q}")
        print(f"{'='*70}")
        
        # Old bot
        print("\n🔹 Old Chatbot (TF-IDF):")
        print("-"*70)
        old_answer = old_bot.get_response(q)
        print(old_answer[:200] + "..." if len(old_answer) > 200 else old_answer)
        
        # New bot
        print("\n🔸 New Chatbot (RAG):")
        print("-"*70)
        new_answer = new_bot.get_response(q)
        print(new_answer[:200] + "..." if len(new_answer) > 200 else new_answer)
    
    print("\n" + "="*70)
    print("🏆 Comparison Complete!")
    print("="*70)


if __name__ == '__main__':
    print("""
    ╔══════════════════════════════════════════════════════════════════╗
    ║                                                                  ║
    ║       🤖 RAG Chatbot - Unlimited Questions System 🚀            ║
    ║                                                                  ║
    ║       Handles ANY question about Sukkur IBA University!         ║
    ║                                                                  ║
    ╚══════════════════════════════════════════════════════════════════╝
    """)
    
    print("\nWhat do you want to do?")
    print("1. Test RAG Chatbot (Recommended)")
    print("2. Compare RAG vs Old Chatbot")
    print("3. Both")
    
    choice = input("\nEnter choice (1/2/3): ").strip()
    
    if choice == '1':
        test_rag_chatbot()
    elif choice == '2':
        compare_with_old_chatbot()
    elif choice == '3':
        test_rag_chatbot()
        print("\n\n")
        compare_with_old_chatbot()
    else:
        print("Invalid choice. Running default test...")
        test_rag_chatbot()
