from .ai_chatbot import AIChatbot

def main():
    print("=== Simple Chatbot ===")
    print("Initializing...")
    
    try:
        # Initialize chatbot
        chatbot = AIChatbot(memory_k=4)
        
        print("\nChatbot is ready!")
        print("Type 'quit' to exit, 'clear' to clear memory, 'stats' for memory stats")
        print("=" * 60)
        
        while True:
            try:
                user_input = input("\nYou: ").strip()
                
                if user_input.lower() == 'quit':
                    print("Goodbye!")
                    break
                elif user_input.lower() == 'clear':
                    chatbot.clear_memory()
                    print("Memory cleared!")
                    continue
                elif user_input.lower() == 'stats':
                    stats = chatbot.get_memory_stats()
                    print("\n--- Memory Stats ---")
                    print(f"Total exchanges: {stats['total_exchanges']}")
                    print(f"Total messages: {stats['total_messages']}")
                    print(f"Conversation turns: {stats['conversation_count']}")
                    continue
                
                print("\nAssistant: ", end="", flush=True)
                response = chatbot.chat(user_input)
                print(response)
                
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except Exception as e:
                print(f"\nError: {str(e)}")
                
    except Exception as e:
        print(f"Error initializing chatbot: {str(e)}")

if __name__ == "__main__":
    main()