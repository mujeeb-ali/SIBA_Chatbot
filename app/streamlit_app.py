"""
WhatsApp/ChatGPT style Streamlit web app for Sukkur IBA University Inquiry Chatbot.

Features:
- Chat interface with message history
- User messages on right (blue), Bot messages on left (gray)
- Enter key to send messages
- Conversation history maintained (persistent with rename/delete)
- Modern UI with custom styling
- Typing animation with realistic delays
- Chat history management (save, load, rename, delete conversations)

Run with: streamlit run app/streamlit_app.py
"""
import os
import time
import json
import importlib.util
import streamlit as st
from datetime import datetime
from pathlib import Path

# Set Gemini API key directly if not already set
if 'GEMINI_API_KEY' not in os.environ:
    os.environ['GEMINI_API_KEY'] = 'AIzaSyD4DKBhHrVDmUQKN4RaSeEuUIoGyN0HmkY'


def _load_chatbot_class():
    """Dynamically load the UniversityChatbot class from chatbot.py"""
    chatbot_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'code', 'chatbot.py'))
    spec = importlib.util.spec_from_file_location('chatbot_module', chatbot_path)
    if spec is None or spec.loader is None:
        return None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, 'UniversityChatbot', None)


# === CHAT HISTORY MANAGEMENT ===
HISTORY_DIR = Path('chat_history')
HISTORY_DIR.mkdir(exist_ok=True)


def get_saved_conversations():
    """Get list of saved conversation files"""
    if not HISTORY_DIR.exists():
        return []
    return sorted([f.stem for f in HISTORY_DIR.glob('*.json')], reverse=True)


def save_conversation(name=None):
    """Save current conversation to file"""
    if not st.session_state.messages:
        return None
    
    if name is None:
        # Auto-generate intelligent name from first user message
        first_user_msg = None
        for msg in st.session_state.messages:
            if msg.get('role') == 'user':
                first_user_msg = msg.get('content', '')
                break
        
        if first_user_msg:
            # Clean and truncate the message for filename
            name = first_user_msg.strip()[:40]  # Max 40 chars
            
            # Remove special characters
            name = "".join(c for c in name if c.isalnum() or c in (' ', '-', '_')).strip()
            
            # If name is too short or empty, use timestamp
            if len(name) < 3:
                name = f"Chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        else:
            name = f"Chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    
    # Clean filename
    safe_name = "".join(c for c in name if c.isalnum() or c in (' ', '-', '_')).strip()
    
    # Use existing filename if this is an update, don't add counter
    filepath = HISTORY_DIR / f"{safe_name}.json"
    
    # Only add counter if this is a NEW conversation (name is None originally)
    # and file already exists
    if name != st.session_state.get('current_chat_name'):
        counter = 1
        while filepath.exists():
            filepath = HISTORY_DIR / f"{safe_name}_{counter}.json"
            counter += 1
    
    conversation_data = {
        'name': safe_name,
        'created': datetime.now().isoformat(),
        'language': st.session_state.get('language', 'English'),
        'messages': st.session_state.messages
    }
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(conversation_data, f, ensure_ascii=False, indent=2)
    
    return filepath.stem


def load_conversation(name):
    """Load conversation from file"""
    filepath = HISTORY_DIR / f"{name}.json"
    if not filepath.exists():
        return False
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        st.session_state.messages = data.get('messages', [])
        st.session_state.language = data.get('language', 'English')
        st.session_state.current_chat_name = name
        return True
    except Exception as e:
        st.error(f"Error loading conversation: {e}")
        return False


def delete_conversation(name):
    """Delete a saved conversation"""
    filepath = HISTORY_DIR / f"{name}.json"
    if filepath.exists():
        filepath.unlink()
        return True
    return False


def rename_conversation(old_name, new_name):
    """Rename a saved conversation"""
    old_path = HISTORY_DIR / f"{old_name}.json"
    safe_new_name = "".join(c for c in new_name if c.isalnum() or c in (' ', '-', '_')).strip()
    new_path = HISTORY_DIR / f"{safe_new_name}.json"
    
    if old_path.exists() and not new_path.exists():
        # Update the name in the JSON data
        with open(old_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        data['name'] = new_name
        
        with open(new_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        old_path.unlink()
        return safe_new_name
    return None


def init_session_state():
    """Initialize session state variables for chat history and language"""
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    
    if 'language' not in st.session_state:
        st.session_state.language = 'English'  # Default language
    
    if 'current_chat_name' not in st.session_state:
        st.session_state.current_chat_name = None
    
    if 'show_rename_dialog' not in st.session_state:
        st.session_state.show_rename_dialog = False
    
    # Add welcome message based on language (centered)
    if len(st.session_state.messages) == 0:
        if st.session_state.language == 'English':
            welcome_msg = 'Welcome to Sukkur IBA University Chatbot! 👋\n\nI can help you with:\n• Admissions & Requirements\n• Fee Structure & Scholarships\n• Programs & Courses\n• Hostel & Facilities\n• Contact Information\n\nHow can I assist you today?'
        else:
            welcome_msg = 'السلام علیکم! Sukkur IBA University Chatbot mein aapka khair maqdam hai! 👋\n\nMain aapki madad kar sakta hoon:\n• Admissions aur Requirements\n• Fee Structure aur Scholarships\n• Programs aur Courses\n• Hostel aur Facilities\n• Contact Information\n\nKya main aapki kuch madad kar sakta hoon?'
        
        st.session_state.messages.append({
            'role': 'welcome',  # Special role for centered welcome
            'content': welcome_msg,
            'timestamp': datetime.now().strftime('%H:%M')
        })


def display_chat_message(message):
    """Display a single chat message with styling"""
    role = message['role']
    content = message['content']
    timestamp = message['timestamp']
    
    if role == 'welcome':
        # Centered welcome message
        formatted_content = content.replace('\\n', '<br>').replace('\n', '<br>')
        st.markdown(f"""
        <div style="display: flex; justify-content: center; margin: 30px 0; padding: 0 20px;">
            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                        color: #ffffff; 
                        padding: 24px 28px; 
                        border-radius: 20px; 
                        max-width: 85%; 
                        text-align: center;
                        box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);">
                <div style="font-size: 16px; line-height: 1.8; color: #ffffff; font-weight: 500;">{formatted_content}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    elif role == 'user':
        # User message - ChatGPT dark style
        st.markdown(f"""
        <div style="display: flex; justify-content: flex-end; margin-bottom: 16px; padding: 0 20px;">
            <div style="background: #6366f1; 
                        color: #ffffff; 
                        padding: 12px 16px; 
                        border-radius: 18px; 
                        max-width: 80%; 
                        font-size: 15px;
                        line-height: 1.5;
                        word-wrap: break-word;">
                {content}
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        # Bot message - ChatGPT dark style with typing animation
        # Format content: Handle both actual newlines AND escaped newlines from CSV
        # Replace literal \n (as text) with <br>
        formatted_content = content.replace('\\n', '<br>')
        # Also replace actual newline characters (just in case)
        formatted_content = formatted_content.replace('\n', '<br>')
        
        st.markdown(f"""
        <div style="display: flex; justify-content: flex-start; margin-bottom: 16px; padding: 0 20px;">
            <div style="background: #2f2f2f; 
                        color: #ececec; 
                        padding: 12px 16px; 
                        border-radius: 18px; 
                        max-width: 80%; 
                        border: 1px solid #3a3a3a;">
                <div style="display: flex; align-items: center; margin-bottom: 8px;">
                    <span style="font-size: 16px; margin-right: 8px;">🎓</span>
                    <span style="font-weight: 600; font-size: 13px; color: #b4b4b4;">IBA Assistant</span>
                </div>
                <div style="font-size: 15px; line-height: 1.6; color: #ececec;">{formatted_content}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)


def main():
    # Page configuration
    st.set_page_config(
        page_title="Sukkur IBA Chatbot",
        page_icon="🎓",
        layout="centered",
        initial_sidebar_state="collapsed"  # Hide sidebar for clean chatbot interface
    )
    
    # Custom CSS for ChatGPT-like dark theme
    st.markdown("""
    <style>
        /* Hide Streamlit branding and sidebar completely */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}
        
        /* Hide sidebar completely */
        section[data-testid="stSidebar"] {
            display: none !important;
        }
        
        /* Hide sidebar toggle button */
        button[kind="header"] {
            display: none !important;
        }
        
        /* Dark ChatGPT-like background */
        .stApp {
            background-color: #212121 !important;
        }
        
        /* Chat container */
        .main .block-container {
            padding-top: 2rem;
            padding-bottom: 1rem;
            max-width: 900px;
        }
        
        /* ChatGPT-style Dark Input box */
        .stTextInput > div > div > input {
            border-radius: 24px !important;
            border: 1px solid #444444 !important;
            padding: 14px 20px !important;
            font-size: 15px !important;
            background: #2f2f2f !important;
            color: #ececec !important;
            transition: all 0.2s ease !important;
            box-shadow: none !important;
            caret-color: #ffffff !important;
        }
        
        .stTextInput > div > div > input:focus {
            border-color: #565656 !important;
            box-shadow: none !important;
            outline: none !important;
            background: #3a3a3a !important;
        }
        
        .stTextInput > div > div > input::placeholder {
            color: #8e8ea0 !important;
            font-weight: 400 !important;
        }
        
        /* ChatGPT-style Send Button */
        .stButton > button {
            background: #2f2f2f !important;
            color: #ececec !important;
            border-radius: 8px !important;
            padding: 10px 20px !important;
            border: 1px solid #444444 !important;
            font-weight: 500 !important;
            font-size: 14px !important;
            transition: all 0.2s ease !important;
        }
        
        .stButton > button:hover {
            background: #3a3a3a !important;
            border-color: #565656 !important;
        }
        
        /* Header styling */
        h1 {
            color: white;
            text-align: center;
            font-size: 3rem;
            margin-bottom: 0;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
            font-weight: 800;
        }
        
        .subtitle {
            color: white;
            text-align: center;
            font-size: 1.2rem;
            opacity: 0.95;
            margin-bottom: 1.5rem;
            text-shadow: 1px 1px 2px rgba(0,0,0,0.2);
            font-weight: 500;
        }
    </style>
    """, unsafe_allow_html=True)
    
    # Initialize session state
    init_session_state()
    
    # Simple header
    st.markdown("""
    <div style="text-align: center; padding: 20px 0 10px 0;">
        <h2 style="color: #ececec; margin: 0; font-weight: 600; font-size: 24px;">Sukkur IBA Assistant</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # Load chatbot
    ChatbotClass = _load_chatbot_class()
    if ChatbotClass is None:
        st.error('❌ Failed to load chatbot backend.')
        return
    
    # Use bilingual dataset for better language support
    dataset_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'data', 'Chatbot_Dataset_bilingual.csv'))
    
    # Initialize bot with LLM support (always reload to get latest data)
    # NOTE: Bot instance is created once but processes each question independently
    # Each question is matched fresh without any memory or caching of previous questions
    if 'bot' not in st.session_state or 'dataset_path' not in st.session_state or st.session_state.dataset_path != dataset_path:
        # Try to get Gemini API key from environment
        gemini_key = os.getenv('GEMINI_API_KEY')
        
        # Initialize with LLM if key available
        st.session_state.bot = ChatbotClass(
            dataset_path,
            use_llm=True,
            gemini_api_key=gemini_key
        )
        st.session_state.dataset_path = dataset_path
    
    # Chat container with typing indicator support
    chat_container = st.container()
    with chat_container:
        for message in st.session_state.messages:
            display_chat_message(message)
        
        # Show typing indicator if bot is processing
        if 'is_typing' in st.session_state and st.session_state.is_typing:
            st.markdown("""
            <div style="display: flex; justify-content: flex-start; margin-bottom: 16px; padding: 0 20px;">
                <div style="background: #2f2f2f; 
                            color: #ececec; 
                            padding: 12px 16px; 
                            border-radius: 18px; 
                            border: 1px solid #3a3a3a;">
                    <div style="display: flex; align-items: center;">
                        <span style="font-size: 16px; margin-right: 8px;">🎓</span>
                        <span style="font-weight: 600; font-size: 13px; color: #b4b4b4;">IBA Assistant</span>
                        <span style="margin-left: 10px; color: #8e8ea0;">typing...</span>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    # Input area - ChatGPT style at bottom
    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Use form to enable Enter key submission
    with st.form(key='message_form', clear_on_submit=True):
        col1, col2 = st.columns([6, 1])
        with col1:
            user_input = st.text_input(
                'Type your message...',
                key='user_input',
                label_visibility='collapsed',
                placeholder='Message Sukkur IBA Chatbot...'
            )
        with col2:
            submit_button = st.form_submit_button('Send 📤')
    
    # Process message when submitted
    if submit_button and user_input.strip():
        # Add user message to chat
        st.session_state.messages.append({
            'role': 'user',
            'content': user_input,
            'timestamp': datetime.now().strftime('%H:%M')
        })
        
        # Auto-save ONLY on first message (create new conversation)
        if len(st.session_state.messages) == 2 and not st.session_state.current_chat_name:  # Welcome + first user message
            saved_name = save_conversation()
            st.session_state.current_chat_name = saved_name
        
        # Set typing indicator
        st.session_state.is_typing = True
        st.rerun()
    
    # If typing, process the message
    if 'is_typing' in st.session_state and st.session_state.is_typing:
        # Get the last user message (CURRENT question only)
        last_message = st.session_state.messages[-1]['content']
        
        # Realistic typing delay (400-1000ms based on query length)
        delay = min(1.0, max(0.4, len(last_message) * 0.02))
        time.sleep(delay)
        
        # Get bot response - FRESH processing for THIS question
        # No caching, no previous context - purely based on current question
        bot_response = st.session_state.bot.get_response(last_message)
        
        # Clear typing indicator
        st.session_state.is_typing = False
        
        # Add bot response to chat
        st.session_state.messages.append({
            'role': 'bot',
            'content': bot_response,
            'timestamp': datetime.now().strftime('%H:%M')
        })
        
        # Update the same file with new messages (don't create new files)
        if st.session_state.current_chat_name:
            save_conversation(st.session_state.current_chat_name)
        
        # Rerun to update chat display
        st.rerun()
    
    # Sidebar is now hidden - all features removed for clean chatbot interface


if __name__ == '__main__':
    main()
