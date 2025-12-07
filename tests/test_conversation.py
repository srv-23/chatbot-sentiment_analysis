"""Unit tests for Conversation Manager"""

import pytest
from src.conversation import Conversation


class TestConversation:
    """Test cases for Conversation class."""
    
    @pytest.fixture
    def conversation(self):
        """Create conversation instance for testing."""
        return Conversation()
    
    def test_conversation_initialization(self, conversation):
        """Test that conversation initializes properly."""
        assert len(conversation.history) == 0
        assert conversation.sentiment_analyzer is not None
    
    def test_add_user_message(self, conversation):
        """Test adding user message."""
        message = "Hello chatbot!"
        entry = conversation.add_user_message(message)
        
        assert entry['type'] == 'user'
        assert entry['text'] == message
        assert 'sentiment' in entry
        assert len(conversation.history) == 1
    
    def test_add_bot_message(self, conversation):
        """Test adding bot message."""
        message = "Hello user!"
        entry = conversation.add_bot_message(message)
        
        assert entry['type'] == 'bot'
        assert entry['text'] == message
        assert len(conversation.history) == 1
    
    def test_get_user_messages(self, conversation):
        """Test retrieving only user messages."""
        conversation.add_user_message("Hello")
        conversation.add_bot_message("Hi there")
        conversation.add_user_message("How are you?")
        
        user_messages = conversation.get_user_messages()
        assert len(user_messages) == 2
        assert user_messages[0] == "Hello"
        assert user_messages[1] == "How are you?"
    
    def test_get_full_history(self, conversation):
        """Test retrieving full history."""
        conversation.add_user_message("Hello")
        conversation.add_bot_message("Hi")
        
        history = conversation.get_full_history()
        assert len(history) == 2
        assert history[0]['type'] == 'user'
        assert history[1]['type'] == 'bot'
    
    def test_get_conversation_sentiment(self, conversation):
        """Test getting conversation-level sentiment."""
        conversation.add_user_message("I love this!")
        conversation.add_user_message("This is wonderful!")
        
        sentiment = conversation.get_conversation_sentiment()
        assert sentiment['overall_label'] == 'positive'
        assert sentiment['message_count'] == 2
    
    def test_get_statement_sentiments(self, conversation):
        """Test getting statement-level sentiments."""
        conversation.add_user_message("I love this!")
        conversation.add_bot_message("That's great!")
        conversation.add_user_message("This is terrible.")
        
        sentiments = conversation.get_statement_sentiments()
        assert len(sentiments) == 2
        assert sentiments[0]['label'] == 'positive'
        assert sentiments[1]['label'] == 'negative'
    
    def test_get_summary(self, conversation):
        """Test getting complete summary."""
        conversation.add_user_message("Hello!")
        conversation.add_bot_message("Hi there!")
        
        summary = conversation.get_summary()
        assert 'start_time' in summary
        assert 'end_time' in summary
        assert 'total_messages' in summary
        assert 'conversation_sentiment' in summary
        assert 'message_history' in summary
    
    def test_clear_conversation(self, conversation):
        """Test clearing conversation history."""
        conversation.add_user_message("Hello")
        conversation.add_bot_message("Hi")
        assert len(conversation.history) > 0
        
        conversation.clear()
        assert len(conversation.history) == 0
    
    def test_conversation_with_mixed_messages(self, conversation):
        """Test conversation with multiple alternating messages."""
        messages = [
            ("I'm happy!", 'user'),
            ("That's great!", 'bot'),
            ("I'm sad now", 'user'),
            ("I'm sorry to hear", 'bot'),
            ("I feel okay", 'user'),
        ]
        
        for text, msg_type in messages:
            if msg_type == 'user':
                conversation.add_user_message(text)
            else:
                conversation.add_bot_message(text)
        
        assert len(conversation.history) == 5
        assert len(conversation.get_user_messages()) == 3
