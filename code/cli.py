"""
Command-line chatbot interface.

Run this script to start a terminal-based conversation. Type 'exit' or 'quit' to end.
"""
import os
import importlib.util


def _load_chatbot_class() -> type:
    """Dynamically load UniversityChatbot from chatbot.py by file path.

    This avoids package import issues when running as a simple script.
    """
    chatbot_path = os.path.abspath(os.path.join(os.path.dirname(__file__), 'chatbot.py'))
    spec = importlib.util.spec_from_file_location('chatbot_module', chatbot_path)
    if spec is None or spec.loader is None:
        raise ImportError('Could not load chatbot.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, 'UniversityChatbot')


def main():
    # Locate dataset relative to this file
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    dataset_path = os.path.join(base_dir, 'data', 'Chatbot_Dataset_Template.csv')

    ChatbotClass = _load_chatbot_class()
    bot = ChatbotClass(dataset_path)

    print("University Inquiry Chatbot (type 'exit' or 'quit' to leave)")
    while True:
        try:
            user = input('You: ').strip()
        except (KeyboardInterrupt, EOFError):
            print('\nGoodbye!')
            break

        if user.lower() in {'exit', 'quit'}:
            print('Goodbye!')
            break

        response = bot.get_response(user)
        print('Bot:', response)


if __name__ == '__main__':
    main()
