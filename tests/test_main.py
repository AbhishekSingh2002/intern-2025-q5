import pytest
from unittest.mock import patch, Mock, MagicMock
import os
import sys
sys.path.append('src')
from main import MemoryChatbot

@pytest.fixture
def chatbot():
    return MemoryChatbot("test_api_key", memory_k=2)

def test_chatbot_initialization(chatbot):
    """Test that chatbot initializes correctly."""
    assert chatbot.conversation_count == 0
    assert len(chatbot.memory) == 0
    stats = chatbot.get_memory_stats()
    assert stats["total_exchanges"] == 0
    assert stats["total_messages"] == 0

def test_get_conversation_history_empty(chatbot):
    """Test conversation history when empty."""
    history = chatbot.get_conversation_history()
    assert history == "No conversation history."

def test_get_conversation_history_with_messages(chatbot):
    """Test conversation history formatting."""
    # Manually add messages to memory for testing
    chatbot.memory = [
        {"role": "user", "content": "Hello"},
        {"role": "assistant", "content": "Hi there!"}
    ]
    
    history = chatbot.get_conversation_history()
    assert "User: Hello" in history
    assert "Assistant: Hi there!" in history

def test_memory_stats(chatbot):
    """Test memory statistics calculation."""
    # Add some messages
    chatbot.memory = [
        {"role": "user", "content": "Test 1"},
        {"role": "assistant", "content": "Response 1"},
        {"role": "user", "content": "Test 2"},
        {"role": "assistant", "content": "Response 2"}
    ]
    
    stats = chatbot.get_memory_stats()
    assert stats["user_messages"] == 2
    assert stats["ai_messages"] == 2
    assert stats["total_messages"] == 4
    assert stats["total_exchanges"] == 2

def test_clear_memory(chatbot):
    """Test memory clearing functionality."""
    # Add some messages first
    chatbot.memory = [
        {"role": "user", "content": "Test"},
        {"role": "assistant", "content": "Response"}
    ]
    chatbot.conversation_count = 5
    
    # Clear memory
    chatbot.clear_memory()
    
    assert len(chatbot.memory) == 0
    assert chatbot.conversation_count == 0

@patch('main.MistralClient')
def test_chat_functionality(mock_openai, chatbot):
    """Test chat functionality with mocked LLM."""
    # Mock the Mistral client and its response
    mock_response = MagicMock()
    mock_choice = MagicMock()
    mock_choice.message = MagicMock()
    mock_choice.message.content = "Hello! How can I help you?"
    mock_response.choices = [mock_choice]
    mock_openai.return_value.chat.return_value = mock_response
    
    response = chatbot.chat("Hello")
    
    assert response == "Hello! How can I help you?"
    assert chatbot.conversation_count == 1
    assert len(chatbot.memory) == 2  # User + AI message

@patch('main.MistralClient')
def test_memory_limit(mock_openai):
    """Test that memory respects the k limit."""
    # Create chatbot with memory_k=2
    chatbot = MemoryChatbot("test_api_key", memory_k=2)
    
    # Mock the Mistral client response
    mock_response = MagicMock()
    mock_choice = MagicMock()
    mock_choice.message = MagicMock()
    mock_choice.message.content = "Response"
    mock_response.choices = [mock_choice]
    mock_openai.return_value.chat.return_value = mock_response
    
    # Have 3 conversations (should exceed k=2 limit)
    chatbot.chat("Message 1")
    chatbot.chat("Message 2")
    chatbot.chat("Message 3")  # This should push out the first exchange
    
    # Should only have 2 exchanges (4 messages) in memory
    stats = chatbot.get_memory_stats()
    assert stats["total_exchanges"] == 2
    assert stats["total_messages"] == 4
    
    # Check that the first message is no longer in memory
    history = chatbot.get_conversation_history()
    assert "Message 1" not in history
    assert "Message 2" in history
    assert "Message 3" in history
