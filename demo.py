"""
Demo script showing the chatbot capabilities with pre-defined conversation flow.
"""
import os
from dotenv import load_dotenv
from src.main import MemoryChatbot

def demo():
    load_dotenv()
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("Please set OPENAI_API_KEY in your .env file")
        return
    
    chatbot = MemoryChatbot(api_key, memory_k=4)
    
    print("=== Memory Chatbot Demo ===")
    print("Demonstrating conversation memory with 4-exchange limit\n")
    
    # Demo conversation flow
    demo_messages = [
        "Hi, my name is Alex and I'm learning about AI.",
        "What did I just tell you my name was?",
        "I'm working on a chatbot project. Can you help me understand memory management?",
        "What's my name again, and what am I working on?",
        "Let's talk about something completely different - what's your favorite color?",
        "Do you remember what I said about my AI project?",  # This should still be remembered
        "Tell me a joke about programming.",
        "What's my name?",  # This might be forgotten due to memory limit
    ]
    
    for i, message in enumerate(demo_messages, 1):
        print(f"Step {i}: {message}")
        response = chatbot.chat(message)
        print(f"Bot: {response}")
        
        # Show memory stats periodically
        if i in [2, 4, 6, 8]:
            stats = chatbot.get_memory_stats()
            print(f"[Memory: {stats['total_exchanges']} exchanges, {stats['total_messages']} messages]")
        
        print("-" * 50)
    
    # Final memory state
    print("\n=== Final Conversation History ===")
    print(chatbot.get_conversation_history())

if __name__ == "__main__":
    demo()
