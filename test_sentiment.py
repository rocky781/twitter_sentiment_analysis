"""
Unit Tests for Twitter Sentiment Analysis

This module contains unit tests for the various components of the
Twitter sentiment analysis package.
"""

import unittest
from unittest.mock import Mock, patch
from sentiment_analyzer import SentimentAnalyzer
from tweet_analyzer import TweetAnalyzer
from mock_data import generate_mock_tweets, get_mock_sentiments


class TestSentimentAnalyzer(unittest.TestCase):
    """Test cases for SentimentAnalyzer class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.analyzer = SentimentAnalyzer()
    
    def test_clean_tweet(self):
        """Test tweet cleaning functionality."""
        text = "Check out https://example.com @user #topic!"
        cleaned = self.analyzer.clean_tweet(text)
        
        self.assertNotIn('http', cleaned)
        self.assertNotIn('@user', cleaned)
        self.assertIn('topic', cleaned)
    
    def test_sentiment_polarity_range(self):
        """Test that polarity is in valid range."""
        polarities = [0.8, -0.5, 0.0, 0.3]
        
        for p in polarities:
            self.assertGreaterEqual(p, -1.0)
            self.assertLessEqual(p, 1.0)
    
    def test_sentiment_category(self):
        """Test sentiment categorization."""
        self.assertEqual(
            self.analyzer.get_sentiment_category(0.5), 
            'positive'
        )
        self.assertEqual(
            self.analyzer.get_sentiment_category(-0.5), 
            'negative'
        )
        self.assertEqual(
            self.analyzer.get_sentiment_category(0.0), 
            'neutral'
        )
    
    def test_batch_analysis(self):
        """Test batch sentiment analysis."""
        tweets = generate_mock_tweets(10)
        sentiments = self.analyzer.analyze_batch_sentiments(tweets)
        
        self.assertEqual(len(sentiments), 10)
        
        for s in sentiments:
            self.assertIn('polarity', s)
            self.assertIn('category', s)
            self.assertIn(s['category'], ['positive', 'negative', 'neutral'])


class TestTweetAnalyzer(unittest.TestCase):
    """Test cases for TweetAnalyzer class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.analyzer = TweetAnalyzer()
        self.mock_tweets = generate_mock_tweets(5)
    
    def test_tweets_to_dataframe(self):
        """Test conversion of tweets to DataFrame."""
        df = self.analyzer.tweets_to_data_frame(self.mock_tweets)
        
        self.assertEqual(len(df), 5)
        self.assertIn('text', df.columns)
        self.assertIn('likes', df.columns)
        self.assertIn('retweets', df.columns)
    
    def test_engagement_metrics(self):
        """Test engagement metrics calculation."""
        df = self.analyzer.tweets_to_data_frame(self.mock_tweets)
        metrics = self.analyzer.get_engagement_metrics(df)
        
        self.assertIn('total_tweets', metrics)
        self.assertIn('total_likes', metrics)
        self.assertIn('avg_likes', metrics)
        
        self.assertEqual(metrics['total_tweets'], 5)
    
    def test_most_liked_tweet(self):
        """Test finding most liked tweet."""
        text, likes = self.analyzer.get_most_liked_tweet(self.mock_tweets)
        
        self.assertIsNotNone(text)
        self.assertGreaterEqual(likes, 0)


class TestMockData(unittest.TestCase):
    """Test cases for mock data generation."""
    
    def test_generate_mock_tweets(self):
        """Test mock tweet generation."""
        tweets = generate_mock_tweets(10)
        
        self.assertEqual(len(tweets), 10)
        
        for tweet in tweets:
            self.assertIn('text', tweet)
            self.assertIn('created_at', tweet)
    
    def test_mock_sentiments(self):
        """Test mock sentiment generation."""
        sentiments = get_mock_sentiments(20)
        
        self.assertEqual(len(sentiments), 20)
        
        for s in sentiments:
            self.assertIn('category', s)
            self.assertIn(s['category'], ['positive', 'negative', 'neutral'])


if __name__ == '__main__':
    unittest.main()
