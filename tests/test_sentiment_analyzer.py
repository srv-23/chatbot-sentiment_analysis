"""Unit tests for Sentiment Analyzer"""

import pytest
from src.sentiment_analyzer import SentimentAnalyzer


class TestSentimentAnalyzer:
    """Test cases for SentimentAnalyzer class."""
    
    @pytest.fixture
    def analyzer(self):
        """Create analyzer instance for testing."""
        return SentimentAnalyzer()
    
    def test_positive_sentiment(self, analyzer):
        """Test positive sentiment detection."""
        result = analyzer.analyze_statement("I love this! It's amazing!")
        assert result['label'] == 'positive'
        assert result['compound'] > 0
    
    def test_negative_sentiment(self, analyzer):
        """Test negative sentiment detection."""
        result = analyzer.analyze_statement("This is terrible and awful.")
        assert result['label'] == 'negative'
        assert result['compound'] < 0
    
    def test_neutral_sentiment(self, analyzer):
        """Test neutral sentiment detection."""
        result = analyzer.analyze_statement("The weather is cloudy today.")
        assert result['label'] == 'neutral'
        assert -0.05 <= result['compound'] <= 0.05
    
    def test_empty_string(self, analyzer):
        """Test handling of empty strings."""
        result = analyzer.analyze_statement("")
        assert result['label'] == 'neutral'
        assert result['compound'] == 0.0
    
    def test_statement_structure(self, analyzer):
        """Test that statement analysis returns required fields."""
        result = analyzer.analyze_statement("Hello world")
        assert 'text' in result
        assert 'compound' in result
        assert 'positive' in result
        assert 'neutral' in result
        assert 'negative' in result
        assert 'label' in result
    
    def test_conversation_analysis_empty(self, analyzer):
        """Test conversation analysis with empty message list."""
        result = analyzer.analyze_conversation([])
        assert result['message_count'] == 0
        assert result['overall_label'] == 'neutral'
    
    def test_conversation_analysis_single_message(self, analyzer):
        """Test conversation analysis with single message."""
        messages = ["I'm so happy!"]
        result = analyzer.analyze_conversation(messages)
        assert result['message_count'] == 1
        assert result['overall_label'] == 'positive'
    
    def test_conversation_analysis_multiple_messages(self, analyzer):
        """Test conversation analysis with multiple messages."""
        messages = [
            "I love this!",
            "This is wonderful!",
            "I'm so happy!",
            "This is okay.",
            "Not great though."
        ]
        result = analyzer.analyze_conversation(messages)
        assert result['message_count'] == 5
        # VADER may classify "Not great though" as positive, so we test the total counts
        assert result['positive_count'] >= 3
    
    def test_trend_calculation_improving(self, analyzer):
        """Test trend calculation for improving mood."""
        # First half: negative, second half: positive
        messages = [
            "This is terrible",
            "I hate this",
            "I love this!",
            "This is amazing!"
        ]
        result = analyzer.analyze_conversation(messages)
        assert result['trend'] == 'improving'
    
    def test_trend_calculation_declining(self, analyzer):
        """Test trend calculation for declining mood."""
        # First half: positive, second half: negative
        messages = [
            "I love this!",
            "This is amazing!",
            "This is terrible",
            "I hate this"
        ]
        result = analyzer.analyze_conversation(messages)
        assert result['trend'] == 'declining'
    
    def test_conversation_analysis_structure(self, analyzer):
        """Test that conversation analysis returns required fields."""
        result = analyzer.analyze_conversation(["Hello", "World"])
        required_fields = [
            'overall_label', 'overall_compound', 'message_count',
            'positive_count', 'negative_count', 'neutral_count', 'trend'
        ]
        for field in required_fields:
            assert field in result
