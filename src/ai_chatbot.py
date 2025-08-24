import os
from typing import List, Dict
from dotenv import load_dotenv
from openai import OpenAI

class AIChatbot:
    def __init__(self, memory_k: int = 4):
        """Initialize the chatbot with memory and API client."""
        # Load environment variables
        load_dotenv()
        print("Loading environment variables...")
        self.api_key = os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            print("ERROR: OPENAI_API_KEY not found in environment variables")
            print("Please create a .env file with: OPENAI_API_KEY=your_api_key_here")
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        
        print("Initializing OpenAI client...")
        self.client = OpenAI(api_key=self.api_key)
        print("OpenAI client initialized successfully")
        self.memory = []
        self.memory_k = memory_k
        self.conversation_count = 0

    def chat(self, user_input: str) -> str:
        """Process user input and generate a response using OpenAI API."""
        self.conversation_count += 1
        
        try:
            # Add user message to memory
            self.memory.append({"role": "user", "content": user_input})
            
            # Limit memory to last k exchanges
            if len(self.memory) > self.memory_k * 2:
                self.memory = self.memory[-(self.memory_k * 2):]
            
            # Prepare messages for the API
            messages = [{"role": "system", "content": "You are a helpful assistant."}]
            messages.extend(self.memory)
            
            # Get response from OpenAI
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages
            )
            
            response_text = response.choices[0].message.content
            
            # Add assistant response to memory
            self.memory.append({"role": "assistant", "content": response_text})
            
            return response_text
            
        except Exception as e:
            return f"Error: {str(e)}"
    
    def clear_memory(self):
        """Clear conversation memory."""
        self.memory = []
        self.conversation_count = 0
    
    def get_memory_stats(self) -> dict:
        """Get statistics about current memory usage."""
        user_messages = sum(1 for msg in self.memory if msg["role"] == "user")
        ai_messages = sum(1 for msg in self.memory if msg["role"] == "assistant")
        
        return {
            "total_exchanges": user_messages,
            "total_messages": len(self.memory),
            "user_messages": user_messages,
            "ai_messages": ai_messages,
            "conversation_count": self.conversation_count
        }