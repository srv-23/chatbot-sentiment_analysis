# Chatbot with Sentiment Analysis

A chatbot that can have conversations and understand what you're feeling through sentiment analysis. It tracks your mood throughout the conversation and even tells you if you're getting happier or sadder as you chat.

## What It Does

- **Talks to you** - The bot responds to your messages with relevant replies
- **Understands your mood** - Analyzes every message to detect if you're happy, sad, or neutral
- **Tracks your emotional journey** - Shows you how your mood changed during the conversation
- **Saves everything** - Keeps a record of the whole conversation in JSON format

## Getting Started

### Installation

1. Clone the repo:
```bash
git clone https://github.com/srv-23/chatbot-sentiment_analysis.git
cd chatbot-sentiment_analysis
```

2. Set up a virtual environment (recommended):
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

3. Install what you need:
```bash
pip install -r requirements.txt
```

### Run It

```bash
python main.py
```

Just type your messages and chat. When you're done, type `quit` or `exit` and it'll show you the sentiment analysis.

## How It Works

### Sentiment Analysis

The bot uses **VADER** (Valence Aware Dictionary and sEntiment Reasoner) to understand sentiment. It's great at understanding casual text, emoji, and slang - basically how people actually talk online.

Each message gets a score from -1 (very negative) to +1 (very positive):
- **Positive**: score ≥ 0.05 😊
- **Negative**: score ≤ -0.05 😢
- **Neutral**: everything in between 😐

### What You See

After the chat ends, you get two levels of analysis:

**Level 1 - Overall Conversation Mood:**
- Your overall sentiment for the whole conversation
- Whether your mood improved, got worse, or stayed the same
- Count of happy, sad, and neutral messages

**Level 2 - Message-by-Message:**
- Exactly how positive/negative each message was
- The breakdown of emotions for each message
- Lets you see exactly where your mood changed

## Project Structure

```
.
├── src/
│   ├── sentiment_analyzer.py    # Does the sentiment analysis
│   ├── conversation.py          # Keeps track of the chat history
│   └── chatbot.py              # The bot engine and responses
├── tests/
│   ├── test_sentiment_analyzer.py
│   ├── test_conversation.py
│   └── test_chatbot.py
├── data/                        # Saved conversations go here
├── main.py                      # Start here
└── requirements.txt             # Dependencies
```

## Example

```
Welcome to SentimentBot!
Type 'quit' or 'exit' to end.

You: Hey! I just finished my project and I'm so happy
SentimentBot: That's awesome! I bet you're proud of yourself.

You: Yeah, I've been working on it for months
SentimentBot: That kind of dedication really pays off!

You: quit

============================================================
OVERALL SENTIMENT ANALYSIS
============================================================
You were: POSITIVE overall
Compound Score: 0.65
Happy Messages: 2
Sad Messages: 0
Neutral Messages: 1

============================================================
MESSAGE-BY-MESSAGE BREAKDOWN
============================================================

"Hey! I just finished my project and I'm so happy"
  → Positive (0.72)

"Yeah, I've been working on it for months"
  → Neutral (0.15)
```

## Testing

Run the tests to make sure everything works:

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=src tests/

# Run specific tests
pytest tests/test_sentiment_analyzer.py -v
```

All tests are passing - around 34 unit tests covering the sentiment analysis, conversation management, and chatbot responses.

## Customizing the Bot

### Add Your Own Responses

Open `src/chatbot.py` and find the `_initialize_patterns()` method. Add your own patterns:

```python
'response_patterns': {
    'hello': ["Hi there!", "Hey! How's it going?", "Hello!"],
    'your_keyword': ["Your response 1", "Your response 2"]
}
```

### Use Different Sentiment Tools

You could swap out VADER for other sentiment analyzers:
```python
from transformers import pipeline
sentiment = pipeline("sentiment-analysis")
```

### Build an API

Turn this into a web service:
```python
from flask import Flask, request
app = Flask(__name__)

@app.route('/chat', methods=['POST'])
def chat():
    message = request.json['message']
    response = chatbot.chat_turn(message)
    return {'response': response}
```

## What Gets Saved

After each conversation, the bot saves everything to `data/conversation_history.json`:

```json
{
  "start_time": "2025-12-07T15:30:00",
  "end_time": "2025-12-07T15:35:00",
  "total_messages": 5,
  "conversation_sentiment": {
    "overall_label": "positive",
    "compound_score": 0.6,
    "trend": "stable"
  },
  "messages": [...]
}
```

## Troubleshooting

**Error: No module named 'nltk'**
- Run `pip install -r requirements.txt` again

**Sentiment seems wrong**
- VADER is pretty good but not perfect. It works best with conversational text.

**Tests failing**
- Make sure all dependencies are installed with `pip install -r requirements.txt`

## Ideas for Later

- Add a web interface
- Store chats in a database instead of JSON files
- Detect specific emotions (not just positive/negative)
- Remember conversations from before
- Add voice input/output
- Build charts showing your mood over time
- Connect to GPT or other AI models for better responses

## License

MIT - Do what you want with it.

---

Made with Python. Last updated December 2025.
