"""Unit tests for Chatbot"""

import pytest
from src.chatbot import Chatbot


class TestChatbot:
    """Test cases for Chatbot class."""
    
    @pytest.fixture
    def chatbot(self):
        """Create chatbot instance for testing."""
        return Chatbot(name="TestBot")
    
    def test_chatbot_initialization(self, chatbot):
        """Test that chatbot initializes properly."""
        assert chatbot.name == "TestBot"
        assert chatbot.conversation is not None
        assert len(chatbot.response_patterns) > 0
        assert len(chatbot.exit_commands) > 0
    
    def test_get_response_greeting(self, chatbot):
        """Test response to greeting."""
        response = chatbot.get_response("hello")
        assert response is not None
        assert len(response) > 0
    
    def test_get_response_gratitude(self, chatbot):
        """Test response to gratitude."""
        response = chatbot.get_response("thank you")
        assert response is not None
        assert len(response) > 0
        assert any(word in response.lower() for word in ['welcome', 'pleasure', 'glad', 'help'])
    
    def test_get_response_default(self, chatbot):
        """Test default response for unknown input."""
        response = chatbot.get_response("xyz123randomtext")
        assert response is not None
        assert len(response) > 0
    
    def test_is_exit_command_quit(self, chatbot):
        """Test exit command recognition - quit."""
        assert chatbot.is_exit_command("quit") is True
        assert chatbot.is_exit_command("QUIT") is True
    
    def test_is_exit_command_exit(self, chatbot):
        """Test exit command recognition - exit."""
        assert chatbot.is_exit_command("exit") is True
        assert chatbot.is_exit_command("EXIT") is True
    
    def test_is_exit_command_goodbye(self, chatbot):
        """Test exit command recognition - goodbye."""
        assert chatbot.is_exit_command("goodbye") is True
        assert chatbot.is_exit_command("GOODBYE") is True
    
    def test_is_not_exit_command(self, chatbot):
        """Test non-exit commands."""
        assert chatbot.is_exit_command("hello") is False
        assert chatbot.is_exit_command("how are you") is False
    
    def test_chat_turn(self, chatbot):
        """Test single chat turn."""
        response = chatbot.chat_turn("Hello!")
        assert response is not None
        assert len(chatbot.conversation.get_user_messages()) == 1
        assert len(chatbot.conversation.history) == 2  # User + Bot
    
    def test_multiple_chat_turns(self, chatbot):
        """Test multiple chat turns."""
        chatbot.chat_turn("Hello!")
        chatbot.chat_turn("How are you?")
        chatbot.chat_turn("That's great!")
        
        assert len(chatbot.conversation.get_user_messages()) == 3
        assert len(chatbot.conversation.history) == 6  # 3 user + 3 bot
    
    def test_get_final_analysis(self, chatbot):
        """Test getting final analysis."""
        chatbot.chat_turn("I'm happy!")
        chatbot.chat_turn("This is great!")
        
        analysis = chatbot.get_final_analysis()
        assert 'start_time' in analysis
        assert 'conversation_sentiment' in analysis
        assert analysis['total_user_messages'] == 2
    
    def test_response_patterns_exist(self, chatbot):
        """Test that response patterns are initialized."""
        patterns = chatbot.response_patterns
        assert len(patterns) > 0
        assert any('greeting' in key or 'identity' in key 
                  for key in patterns.keys())
    
    def test_chatbot_name_in_responses(self, chatbot):
        """Test that chatbot name appears in relevant responses."""
        response = chatbot.get_response("who are you")
        # The name should appear in at least one of the responses for identity questions
        assert "chatbot" in response.lower() or chatbot.name.lower() in response.lower()
