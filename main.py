"""Main entry point for the Chatbot with Sentiment Analysis"""

from src.chatbot import Chatbot
import json


def main():
    """Run the chatbot application."""
    chatbot = Chatbot(name="SentimentBot")
    
    # Start interactive conversation
    chatbot.start_interactive_session()
    
    # Display analysis after conversation ends
    print("\n")
    chatbot.display_full_analysis()
    
    # Optionally save conversation history
    summary = chatbot.get_final_analysis()
    print("\n" + "="*60)
    print("Saving conversation history...")
    with open('data/conversation_history.json', 'w') as f:
        json.dump(summary, f, indent=2)
    print("Conversation saved to data/conversation_history.json")


if __name__ == "__main__":
    main()
