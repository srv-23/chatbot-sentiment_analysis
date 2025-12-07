"""Chatbot Module - Flexible Conversation Engine"""

import random
from typing import Optional, Dict, List
from .conversation import Conversation


class Chatbot:
    """
    Simple rule-based chatbot with flexible response logic.
    Integrates with conversation management and sentiment analysis.
    """
    
    def __init__(self, name: str = "ChatBot"):
        """
        Initialize chatbot.
        
        Args:
            name: Name of the chatbot
        """
        self.name = name
        self.conversation = Conversation()
        self.response_patterns = self._initialize_patterns()
        self.exit_commands = {'quit', 'exit', 'bye', 'goodbye', 'stop', 'end'}
    
    def _initialize_patterns(self) -> Dict[str, List[str]]:
        """
        Initialize pattern-response mappings for chatbot replies.
        
        Returns:
            Dictionary mapping keywords to possible responses
        """
        return {
            'greeting': [
                "Hello! I'm happy to chat with you. How can I help you today?",
                "Hi there! What's on your mind?",
                "Hey! It's nice to meet you. What would you like to talk about?",
            ],
            'how_are_you': [
                "I'm doing great! Thanks for asking. How about you?",
                "I'm functioning well! How are things with you?",
                "I'm here and ready to help! How are you feeling?",
            ],
            'gratitude': [
                "You're welcome! Happy to help.",
                "My pleasure! Anything else I can assist with?",
                "Glad I could help! Feel free to ask more questions.",
            ],
            'apology': [
                "No worries at all! Everyone makes mistakes.",
                "It's all good! Let's move forward together.",
                "No problem! I appreciate your honesty.",
            ],
            'positive': [
                "That's wonderful to hear! I'm glad you're feeling positive.",
                "I'm happy you're having such positive thoughts!",
                "That sounds amazing! Tell me more!",
            ],
            'negative': [
                "I'm sorry to hear that. Would you like to talk about it?",
                "That sounds frustrating. What's bothering you?",
                "I understand things can be tough sometimes. Want to discuss it?",
            ],
            'identity': [
                f"I'm {self.name}, your sentiment-aware chatbot!",
                f"My name is {self.name}. Nice to meet you!",
                "I'm a chatbot designed to have meaningful conversations and understand emotions.",
            ],
            'capabilities': [
                "I can chat with you, understand your sentiment, and provide analysis of our conversation!",
                "I can engage in conversation and analyze the emotions expressed throughout our chat.",
                "I'm here to listen, respond, and analyze the sentiment of our discussion.",
            ],
        }
    
    def get_response(self, user_input: str) -> str:
        """
        Generate a response based on user input.
        
        Args:
            user_input: User's message
            
        Returns:
            Bot's response message
        """
        user_lower = user_input.lower().strip()
        
        # Define keyword patterns
        patterns = {
            'greeting': ['hello', 'hi', 'hey', 'greetings'],
            'how_are_you': ['how are you', 'how are you doing', 'how do you do'],
            'gratitude': ['thank you', 'thanks', 'appreciate', 'grateful'],
            'apology': ['sorry', 'apologize', 'my bad', 'my mistake'],
            'positive': ['love', 'amazing', 'awesome', 'great', 'excellent', 'wonderful'],
            'negative': ['hate', 'bad', 'terrible', 'awful', 'horrible', 'disgusting'],
            'identity': ['name', 'who are you', 'what are you'],
            'capabilities': ['what can you do', 'capabilities', 'features'],
        }
        
        # Check for pattern matches
        for pattern_type, keywords in patterns.items():
            for keyword in keywords:
                if keyword in user_lower:
                    return random.choice(self.response_patterns[pattern_type])
        
        # Default responses
        default_responses = [
            "That's interesting! Tell me more.",
            "I see. Can you elaborate on that?",
            "That's a good point. What else is on your mind?",
            "Fascinating! How does that make you feel?",
            "I understand. What brought you to think about that?",
        ]
        
        return random.choice(default_responses)
    
    def chat_turn(self, user_input: str) -> str:
        """
        Process one conversation turn: user input -> bot response.
        
        Args:
            user_input: User's message
            
        Returns:
            Bot's response
        """
        # Add user message to conversation
        self.conversation.add_user_message(user_input)
        
        # Generate and add bot response
        response = self.get_response(user_input)
        self.conversation.add_bot_message(response)
        
        return response
    
    def is_exit_command(self, user_input: str) -> bool:
        """Check if user wants to end conversation."""
        return user_input.lower().strip() in self.exit_commands
    
    def start_interactive_session(self):
        """
        Start an interactive chatting session.
        Continues until user exits or enters an exit command.
        """
        print(f"\n{'='*60}")
        print(f"Welcome to {self.name}!")
        print("I can chat with you and analyze sentiment throughout our conversation.")
        print("Type 'quit' or 'exit' to end the conversation.")
        print(f"{'='*60}\n")
        
        while True:
            try:
                user_input = input("You: ").strip()
                
                if not user_input:
                    continue
                
                if self.is_exit_command(user_input):
                    print(f"\n{self.name}: Goodbye! Thanks for chatting with me.")
                    break
                
                response = self.chat_turn(user_input)
                print(f"\n{self.name}: {response}\n")
                
            except KeyboardInterrupt:
                print(f"\n{self.name}: Interrupted. Goodbye!")
                break
    
    def get_final_analysis(self) -> Dict:
        """
        Get final sentiment analysis after conversation ends.
        
        Returns:
            Complete conversation summary with sentiment analysis
        """
        return self.conversation.get_summary()
    
    def display_tier1_analysis(self):
        """Display Tier 1 conversation-level sentiment analysis."""
        analysis = self.conversation.get_conversation_sentiment()
        
        print(f"\n{'='*60}")
        print("TIER 1 - CONVERSATION-LEVEL SENTIMENT ANALYSIS")
        print(f"{'='*60}")
        print(f"Overall Sentiment: {analysis['overall_label'].upper()}")
        print(f"Overall Compound Score: {analysis['overall_compound']}")
        print(f"Positive Messages: {analysis['positive_count']}")
        print(f"Negative Messages: {analysis['negative_count']}")
        print(f"Neutral Messages: {analysis['neutral_count']}")
        print(f"Mood Trend: {analysis['trend'].upper()}")
        print(f"Total Messages Analyzed: {analysis['message_count']}")
    
    def display_tier2_analysis(self):
        """Display Tier 2 statement-level sentiment analysis."""
        user_messages = self.conversation.get_user_messages()
        sentiments = self.conversation.get_statement_sentiments()
        
        print(f"\n{'='*60}")
        print("TIER 2 - STATEMENT-LEVEL SENTIMENT ANALYSIS")
        print(f"{'='*60}\n")
        
        for i, (msg, sentiment) in enumerate(zip(user_messages, sentiments), 1):
            print(f"Message {i}: {msg}")
            print(f"  Sentiment: {sentiment['label'].upper()}")
            print(f"  Compound Score: {sentiment['compound']}")
            print(f"  Positive: {sentiment['positive']}, Neutral: {sentiment['neutral']}, Negative: {sentiment['negative']}")
            print()
    
    def display_full_analysis(self):
        """Display both Tier 1 and Tier 2 analysis."""
        self.display_tier1_analysis()
        self.display_tier2_analysis()
