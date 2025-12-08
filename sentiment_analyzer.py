"""
Sentiment Analysis Module

This module provides a SentimentAnalyzer class for performing sentiment
analysis on tweet text using TextBlob and other NLP techniques.
"""

from textblob import TextBlob
import re


class SentimentAnalyzer:
    """
    A class for analyzing sentiment in text content.
    
    This class uses TextBlob for sentiment analysis and provides methods to:
    - Analyze sentiment polarity
    - Categorize sentiment (positive, negative, neutral)
    - Extract subjectivity
    - Process tweet text
    """
    
    def __init__(self):
        """Initialize the sentiment analyzer."""
        self.subjectivity_threshold = 0.5
    
    def clean_tweet(self, tweet_text):
        """
        Clean tweet text by removing URLs, mentions, and special characters.
        
        Args:
            tweet_text (str): Raw tweet text
            
        Returns:
            str: Cleaned tweet text
        """
        if not tweet_text:
            return ""
        
        cleaned = re.sub(r'http\S+|www\S+|https\S+', '', tweet_text)
        cleaned = re.sub(r'@\w+', '', cleaned)
        cleaned = re.sub(r'#(\w+)', r'\1', cleaned)
        cleaned = re.sub(r'[^\w\s]', '', cleaned)
        cleaned = re.sub(r'\s+', ' ', cleaned).strip()
        
        return cleaned
    
    def get_sentiment_polarity(self, text):
        """
        Get the sentiment polarity of text using TextBlob.
        
        Polarity ranges from -1 (negative) to 1 (positive).
        
        Args:
            text (str): Text to analyze
            
        Returns:
            float: Sentiment polarity score
        """
        if not text:
            return 0.0
        
        cleaned_text = self.clean_tweet(text)
        analysis = TextBlob(cleaned_text)
        
        return analysis.sentiment.polarity
    
    def get_sentiment_subjectivity(self, text):
        """
        Get the subjectivity of text using TextBlob.
        
        Subjectivity ranges from 0 (objective) to 1 (subjective).
        
        Args:
            text (str): Text to analyze
            
        Returns:
            float: Subjectivity score
        """
        if not text:
            return 0.0
        
        cleaned_text = self.clean_tweet(text)
        analysis = TextBlob(cleaned_text)
        
        return analysis.sentiment.subjectivity
    
    def get_sentiment_category(self, polarity):
        """
        Categorize sentiment based on polarity score.
        
        Args:
            polarity (float): Polarity score from -1 to 1
            
        Returns:
            str: Sentiment category (positive, negative, or neutral)
        """
        if polarity > 0.1:
            return "positive"
        elif polarity < -0.1:
            return "negative"
        else:
            return "neutral"
    
    def analyze_tweet_sentiment(self, tweet):
        """
        Analyze sentiment of a single tweet.
        
        Args:
            tweet: Tweet object with text attribute
            
        Returns:
            dict: Dictionary with polarity, subjectivity, and category
        """
        text = tweet.text if hasattr(tweet, 'text') else str(tweet)
        
        polarity = self.get_sentiment_polarity(text)
        subjectivity = self.get_sentiment_subjectivity(text)
        category = self.get_sentiment_category(polarity)
        
        return {
            'polarity': polarity,
            'subjectivity': subjectivity,
            'category': category
        }
    
    def analyze_batch_sentiments(self, tweets):
        """
        Analyze sentiment for a batch of tweets.
        
        Args:
            tweets (list): List of tweet objects
            
        Returns:
            list: List of sentiment dictionaries
        """
        sentiments = []
        
        for tweet in tweets:
            sentiment = self.analyze_tweet_sentiment(tweet)
            sentiments.append(sentiment)
        
        return sentiments
    
    def get_sentiment_summary(self, sentiments):
        """
        Get a summary of sentiment distribution.
        
        Args:
            sentiments (list): List of sentiment dictionaries
            
        Returns:
            dict: Summary with counts and percentages
        """
        if not sentiments:
            return {}
        
        categories = [s['category'] for s in sentiments]
        total = len(categories)
        
        return {
            'total_tweets': total,
            'positive': categories.count('positive'),
            'negative': categories.count('negative'),
            'neutral': categories.count('neutral'),
            'positive_pct': categories.count('positive') / total * 100,
            'negative_pct': categories.count('negative') / total * 100,
            'neutral_pct': categories.count('neutral') / total * 100,
            'avg_polarity': sum(s['polarity'] for s in sentiments) / total,
            'avg_subjectivity': sum(s['subjectivity'] for s in sentiments) / total
        }
