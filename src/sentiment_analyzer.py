"""Sentiment Analysis Module - Tier 1 & Tier 2 Implementation"""

from nltk.sentiment import SentimentIntensityAnalyzer
from typing import Dict, List, Tuple
import nltk

# Download required NLTK data
try:
    nltk.data.find('sentiment/vader_lexicon')
except LookupError:
    nltk.download('vader_lexicon')


class SentimentAnalyzer:
    """
    Performs sentiment analysis on text using VADER (Valence Aware Dictionary and sEntiment Reasoner).
    Supports both individual statement analysis (Tier 2) and conversation-level analysis (Tier 1).
    """
    
    def __init__(self):
        """Initialize the sentiment analyzer with VADER."""
        self.sia = SentimentIntensityAnalyzer()
    
    def analyze_statement(self, text: str) -> Dict:
        """
        Analyze sentiment of a single statement (Tier 2).
        
        Args:
            text: Input text to analyze
            
        Returns:
            Dictionary with sentiment scores and label
        """
        if not text or not text.strip():
            return {
                'text': text,
                'compound': 0.0,
                'positive': 0.0,
                'neutral': 1.0,
                'negative': 0.0,
                'label': 'neutral'
            }
        
        scores = self.sia.polarity_scores(text)
        
        # Determine sentiment label
        compound = scores['compound']
        if compound >= 0.05:
            label = 'positive'
        elif compound <= -0.05:
            label = 'negative'
        else:
            label = 'neutral'
        
        return {
            'text': text,
            'compound': round(compound, 4),
            'positive': round(scores['pos'], 4),
            'neutral': round(scores['neu'], 4),
            'negative': round(scores['neg'], 4),
            'label': label
        }
    
    def analyze_conversation(self, messages: List[str]) -> Dict:
        """
        Analyze sentiment of entire conversation (Tier 1).
        
        Args:
            messages: List of text messages from the conversation
            
        Returns:
            Dictionary with overall sentiment analysis
        """
        if not messages:
            return {
                'overall_label': 'neutral',
                'overall_compound': 0.0,
                'message_count': 0,
                'average_compound': 0.0,
                'positive_count': 0,
                'negative_count': 0,
                'neutral_count': 0,
                'trend': 'stable'
            }
        
        individual_scores = []
        positive_count = 0
        negative_count = 0
        neutral_count = 0
        
        for message in messages:
            analysis = self.analyze_statement(message)
            individual_scores.append(analysis['compound'])
            
            if analysis['label'] == 'positive':
                positive_count += 1
            elif analysis['label'] == 'negative':
                negative_count += 1
            else:
                neutral_count += 1
        
        average_compound = sum(individual_scores) / len(individual_scores)
        
        # Determine overall label
        if average_compound >= 0.05:
            overall_label = 'positive'
        elif average_compound <= -0.05:
            overall_label = 'negative'
        else:
            overall_label = 'neutral'
        
        # Determine trend
        trend = self._calculate_trend(individual_scores)
        
        return {
            'overall_label': overall_label,
            'overall_compound': round(average_compound, 4),
            'message_count': len(messages),
            'average_compound': round(average_compound, 4),
            'positive_count': positive_count,
            'negative_count': negative_count,
            'neutral_count': neutral_count,
            'trend': trend,
            'individual_scores': individual_scores
        }
    
    def _calculate_trend(self, scores: List[float]) -> str:
        """
        Calculate mood trend across conversation.
        
        Args:
            scores: List of sentiment compound scores
            
        Returns:
            Trend description: 'improving', 'declining', or 'stable'
        """
        if len(scores) < 2:
            return 'stable'
        
        first_half_avg = sum(scores[:len(scores)//2]) / (len(scores)//2)
        second_half_avg = sum(scores[len(scores)//2:]) / (len(scores) - len(scores)//2)
        
        difference = second_half_avg - first_half_avg
        
        if difference > 0.1:
            return 'improving'
        elif difference < -0.1:
            return 'declining'
        else:
            return 'stable'
