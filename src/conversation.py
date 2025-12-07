"""Conversation Management Module"""

from typing import List, Dict, Tuple
from datetime import datetime
from .sentiment_analyzer import SentimentAnalyzer


class Conversation:
    """
    Manages conversation history and integrates sentiment analysis.
    Supports both Tier 1 (conversation-level) and Tier 2 (statement-level) analysis.
    """
    
    def __init__(self):
        """Initialize conversation with empty history."""
        self.history: List[Dict] = []
        self.sentiment_analyzer = SentimentAnalyzer()
        self.start_time = datetime.now()
    
    def add_user_message(self, message: str) -> Dict:
        """
        Add user message to conversation with Tier 2 sentiment analysis.
        
        Args:
            message: User's message text
            
        Returns:
            Message entry with sentiment analysis
        """
        sentiment = self.sentiment_analyzer.analyze_statement(message)
        
        entry = {
            'type': 'user',
            'text': message,
            'timestamp': datetime.now().isoformat(),
            'sentiment': sentiment
        }
        
        self.history.append(entry)
        return entry
    
    def add_bot_message(self, message: str) -> Dict:
        """
        Add bot message to conversation.
        
        Args:
            message: Bot's response message
            
        Returns:
            Message entry
        """
        entry = {
            'type': 'bot',
            'text': message,
            'timestamp': datetime.now().isoformat()
        }
        
        self.history.append(entry)
        return entry
    
    def get_user_messages(self) -> List[str]:
        """Get all user messages from conversation."""
        return [msg['text'] for msg in self.history if msg['type'] == 'user']
    
    def get_full_history(self) -> List[Dict]:
        """Get complete conversation history."""
        return self.history.copy()
    
    def get_conversation_sentiment(self) -> Dict:
        """
        Get Tier 1 conversation-level sentiment analysis.
        
        Returns:
            Overall sentiment analysis for entire conversation
        """
        user_messages = self.get_user_messages()
        return self.sentiment_analyzer.analyze_conversation(user_messages)
    
    def get_statement_sentiments(self) -> List[Dict]:
        """
        Get Tier 2 statement-level sentiment for all user messages.
        
        Returns:
            List of sentiment analyses for each user message
        """
        return [msg['sentiment'] for msg in self.history if msg['type'] == 'user']
    
    def get_summary(self) -> Dict:
        """
        Get complete conversation summary with both Tier 1 and Tier 2 analysis.
        
        Returns:
            Comprehensive summary including conversation history and sentiments
        """
        return {
            'start_time': self.start_time.isoformat(),
            'end_time': datetime.now().isoformat(),
            'total_messages': len(self.history),
            'total_user_messages': len(self.get_user_messages()),
            'conversation_sentiment': self.get_conversation_sentiment(),
            'message_history': self.history
        }
    
    def clear(self):
        """Clear conversation history."""
        self.history.clear()
        self.start_time = datetime.now()
