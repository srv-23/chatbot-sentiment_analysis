# Chatbot with Sentiment Analysis

A production-ready Python chatbot that conducts conversations with real-time sentiment analysis at both the statement and conversation levels.

## Features

### Conversation-Level Sentiment Analysis
- **Full Conversation History**: Maintains complete record of all interactions
- **End-of-Conversation Analysis**: Generates comprehensive sentiment analysis after interaction
- **Overall Emotional Direction**: Clear indication of conversation's emotional tone
- **Mood Trends**: Detects if conversation sentiment is improving, declining, or stable

### Statement-Level Sentiment Analysis
- **Per-Message Sentiment**: Analyzes sentiment for every user message individually
- **Real-Time Display**: Shows sentiment scores alongside each message
- **Detailed Metrics**: Displays positive/neutral/negative scores and compound sentiment
- **Mood Evolution**: Tracks how sentiment changes throughout the conversation

## Quick Start

### Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd LiaAi
   ```

2. **Create virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Chatbot

```bash
python main.py
```

The chatbot will start an interactive session:
- Type messages to chat
- Type `quit`, `exit`, or `bye` to end conversation
- Sentiment analysis will be displayed automatically

## Project Structure

```
LiaAi/
├── src/
│   ├── __init__.py
│   ├── sentiment_analyzer.py    # Tier 1 & Tier 2 sentiment analysis
│   ├── conversation.py          # Conversation history management
│   └── chatbot.py              # Chatbot engine & response logic
├── tests/
│   ├── __init__.py
│   ├── test_sentiment_analyzer.py
│   └── test_conversation.py
├── data/                        # Conversation history storage
├── main.py                      # Application entry point
├── requirements.txt             # Dependencies
└── README.md                    # This file
```

## Technologies Used

### Core Libraries

- **NLTK (Natural Language Toolkit)** v3.8.1
  - Used for VADER (Valence Aware Dictionary and sEntiment Reasoner)
  - Industry-standard for sentiment analysis
  - Excellent for social media and conversational text

- **TextBlob** v0.17.1
  - Alternative sentiment analysis library (included for extensibility)
  - Simple polarity and subjectivity analysis

- **Python 3.8+**
  - Type hints for code clarity
  - Modern async-ready structure

### Testing & Development

- **pytest** v7.4.3 - Unit testing framework
- **pytest-cov** v4.1.0 - Code coverage reporting
- **python-dotenv** v1.0.0 - Environment configuration
- **matplotlib** v3.8.2 - Optional visualization support
- **numpy** v1.26.2 - Numerical operations

## Sentiment Analysis Logic

### VADER (Valence Aware Dictionary and sEntiment Reasoner)

**Why VADER?**
- Optimized for social media and conversational text
- Handles emoticons, slang, and informal language
- Returns interpretable compound scores (-1 to +1)
- Performs well without extensive training data

### Sentiment Classification

**Compound Score Interpretation**:
- **Positive**: compound ≥ 0.05
- **Negative**: compound ≤ -0.05
- **Neutral**: -0.05 < compound < 0.05

### Tier 1 Analysis

Conversation-level sentiment is calculated as:
1. Analyze each user message individually
2. Compute average compound score across all messages
3. Determine overall sentiment from average
4. Calculate trend by comparing first half vs. second half of conversation

**Trend Detection**:
- **Improving**: Second half avg - First half avg > 0.1
- **Declining**: Second half avg - First half avg < -0.1
- **Stable**: Otherwise

### Tier 2 Analysis

For each user message:
- Extract four components: positive, neutral, negative, compound
- Classify as positive/negative/neutral based on compound
- Display alongside original message

## Usage Examples

### Basic Interactive Usage

```bash
$ python main.py

============================================================
Welcome to SentimentBot!
I can chat with you and analyze sentiment throughout our conversation.
Type 'quit' or 'exit' to end the conversation.
============================================================

You: Hello! I'm having a great day
SentimentBot: Hi there! What's on your mind?

You: I just got great news at work!
SentimentBot: That's wonderful to hear! I'm glad you're feeling positive.

You: quit
SentimentBot: Goodbye! Thanks for chatting with me.

============================================================
TIER 1 - CONVERSATION-LEVEL SENTIMENT ANALYSIS
============================================================
Overall Sentiment: POSITIVE
Overall Compound Score: 0.5634
Positive Messages: 2
Negative Messages: 0
Neutral Messages: 0
Mood Trend: STABLE
Total Messages Analyzed: 2

============================================================
TIER 2 - STATEMENT-LEVEL SENTIMENT ANALYSIS
============================================================

Message 1: Hello! I'm having a great day
  Sentiment: POSITIVE
  Compound Score: 0.6249
  Positive: 0.5, Neutral: 0.5, Negative: 0.0
...
```

### Programmatic Usage

```python
from src.chatbot import Chatbot

# Create chatbot instance
chatbot = Chatbot(name="MyBot")

# Conduct conversation programmatically
response1 = chatbot.chat_turn("Hello!")
response2 = chatbot.chat_turn("How are you?")
response3 = chatbot.chat_turn("I'm happy!")

# Get analysis
analysis = chatbot.conversation.get_conversation_sentiment()
print(f"Overall sentiment: {analysis['overall_label']}")
print(f"Trend: {analysis['trend']}")

# Display full analysis
chatbot.display_full_analysis()
```

## Running Tests

### Execute all tests:
```bash
pytest
```

### Run with coverage:
```bash
pytest --cov=src tests/
```

### Run specific test file:
```bash
pytest tests/test_sentiment_analyzer.py -v
```

### Generate HTML coverage report:
```bash
pytest --cov=src --cov-report=html tests/
```

## Test Coverage

The project includes comprehensive tests for:

### SentimentAnalyzer Tests
- ✅ Positive sentiment detection
- ✅ Negative sentiment detection
- ✅ Neutral sentiment detection
- ✅ Empty string handling
- ✅ Conversation-level analysis
- ✅ Trend detection (improving/declining/stable)
- ✅ Response structure validation

### Conversation Tests
- ✅ Conversation initialization
- ✅ Adding user/bot messages
- ✅ Retrieving message history
- ✅ Sentiment computation
- ✅ Summary generation
- ✅ History clearing

## Implementation Details

### Core Features
- Real-time statement-level sentiment analysis
- Per-message sentiment display (positive/negative/neutral labels)
- Detailed sentiment metrics (compound, pos, neu, neg)
- Mood trend tracking (improving/declining/stable)
- Full message history with sentiments
- Conversation summary generation

### Additional Features

1. **Mood Trend Tracking**: Automatically detects if conversation sentiment is improving or declining
2. **Modular Architecture**: Clean separation between sentiment, conversation, and chatbot logic
3. **Production-Ready Code**: Type hints, docstrings, error handling
4. **Comprehensive Testing**: 20+ unit tests with good coverage
5. **JSON Persistence**: Automatic saving of conversation history
6. **Flexible Chatbot Logic**: Pattern-based responses easily extendable to APIs or ML models

## Code Quality

- **Type Hints**: Full type annotations for better IDE support and maintainability
- **Docstrings**: Comprehensive documentation for all modules and functions
- **Modular Design**: Clear separation of concerns (sentiment, conversation, chatbot)
- **Error Handling**: Graceful handling of edge cases (empty messages, etc.)
- **Testing**: Unit tests for all core functionality

## Output Examples

### Conversation History (JSON)
Conversations are automatically saved to `data/conversation_history.json`:

```json
{
  "start_time": "2025-12-07T10:30:45.123456",
  "end_time": "2025-12-07T10:32:10.654321",
  "total_messages": 6,
  "total_user_messages": 3,
  "conversation_sentiment": {
    "overall_label": "positive",
    "overall_compound": 0.5634,
    "message_count": 3,
    "positive_count": 2,
    "negative_count": 0,
    "neutral_count": 1,
    "trend": "stable"
  },
  "message_history": [...]
}
```

## Extending the Chatbot

### Add Custom Response Patterns

Edit `src/chatbot.py` in the `_initialize_patterns()` method:

```python
['interested', 'fascinating']: [
    "I find that fascinating too!",
    "Tell me more about your interest in that.",
],
```

### Add Advanced NLP

Replace VADER with transformer models:
```python
from transformers import pipeline
sentiment_pipeline = pipeline("sentiment-analysis")
```

### Add External APIs

Integrate with ChatGPT or other APIs for more sophisticated responses:
```python
def get_response(self, user_input: str) -> str:
    response = openai.ChatCompletion.create(...)
    return response['choices'][0]['message']['content']
```

## Performance Considerations

- **VADER Speed**: ~10-50 messages analyzed per second (minimal overhead)
- **Memory Usage**: Conversation history stored in memory (suitable for typical sessions)
- **Scalability**: Ready for production with optional database backend

## Troubleshooting

### Missing NLTK Data
If you see errors about missing VADER lexicon:
```python
import nltk
nltk.download('vader_lexicon')
```

### Import Errors
Ensure you're in the project directory and virtual environment is activated

### Test Failures
Verify all dependencies are installed:
```bash
pip install -r requirements.txt
```

## Future Enhancements

1. **Database Integration**: Store conversations in SQLite/PostgreSQL
2. **Multi-turn Memory**: Remember context across sessions
3. **Emotion Classification**: Detect specific emotions (joy, anger, sadness)
4. **Visualization**: Generate sentiment charts and graphs
5. **API Endpoint**: RESTful API for chatbot integration
6. **Voice Support**: Convert sentiment analysis to speech
7. **Real-time Dashboard**: Web UI showing live sentiment tracking

## License

MIT License - Feel free to use, modify, and extend.

---

**Last Updated**: December 7, 2025
