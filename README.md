# Q5: Chat Memory with LangChain

A AI-Powered Chatbot with Memory

A Python-based chatbot that uses OpenAI's API to generate responses while maintaining conversation context.

## Features

- Integration with OpenAI's GPT-3.5-turbo model
- Maintains conversation history (last 4 exchanges)
- CLI interface with interactive commands
- Memory management with automatic pruning
- Conversation statistics tracking
- Error handling for API-related issues

## Prerequisites

- Python 3.8+
- OpenAI API key with sufficient quota
- Required Python packages (see `requirements.txt`)

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Create a `.env` file in the project root with your OpenAI API key:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```
   Replace `your_api_key_here` with your actual OpenAI API key.

3. Run the chatbot:
   ```bash
   python -m src.main
   ```

## Usage

- Type your message and press Enter to chat
- Type `stats` to see conversation statistics
- Type `clear` to clear the conversation memory
- Type `quit` or `exit` to end the session

## Error Handling

- If you see a quota exceeded error, check your OpenAI account billing
- For other API errors, check your internet connection and API key validity

## Demo

Run the automated demo:
```bash
python demo.py
```

## Memory Management

- Keeps exactly 4 user-assistant exchanges in memory
- Automatically removes oldest exchanges when limit exceeded
- Each exchange = 1 user message + 1 assistant response
- Memory persists throughout the session until cleared

## Testing

Run the test suite:
```bash
pytest tests/ -v
```

Tests cover memory limits, conversation history, clearing functionality, and error handling.
