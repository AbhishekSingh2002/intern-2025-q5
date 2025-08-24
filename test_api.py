import os
from dotenv import load_dotenv
from openai import OpenAI

def test_openai_connection():
    print("Testing OpenAI API connection...")
    
    # Load environment variables
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        print("❌ ERROR: OPENAI_API_KEY not found in .env file")
        print("Please create a .env file with: OPENAI_API_KEY=your_api_key_here")
        return False
    
    try:
        print("🔑 Found API key. Testing connection to OpenAI...")
        client = OpenAI(api_key=api_key)
        
        # Make a simple API call
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Say 'test successful'"}]
        )
        
        result = response.choices[0].message.content
        print(f"✅ Connection successful! API response: {result}")
        return True
        
    except Exception as e:
        print(f"❌ Error connecting to OpenAI: {str(e)}")
        if "Incorrect API key" in str(e):
            print("The provided API key appears to be invalid.")
        return False

if __name__ == "__main__":
    test_openai_connection()
