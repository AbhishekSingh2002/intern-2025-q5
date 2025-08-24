# Q5: Chat Memory with LangChain

A CLI chatbot that remembers the last 4 user-assistant conversation exchanges using LangChain's ConversationBufferMemory.

## Features

- Remembers last 4 user-assistant exchanges
- CLI interface with interactive commands
- Memory management with automatic pruning
- Conversation history display
- Memory statistics tracking
- Structured logging

## Commands

- `hi/hello/hey`: Greet the chatbot
- `how are you`: Check the bot's status
- `date/today`: Get the current date
- `stats`: Show memory statistics
- `clear`: Clear conversation memory
- `quit/exit`: Exit the chatbot

## Setup

1. Install dependencies: `pip install -r requirements.txt`
2. Run the chatbot: `python -m src.main`

## Features

- Simple pattern-matching responses
- Conversation memory (last 4 exchanges)
- Memory statistics tracking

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
