"""
Example Usage Scripts

This module contains example scripts demonstrating how to use the
Twitter sentiment analysis tools.
"""

from twitter_client import TwitterClient
from tweet_analyzer import TweetAnalyzer
from sentiment_analyzer import SentimentAnalyzer
from mock_data import generate_mock_tweets


def example_analyze_user():
    """
    Example: Analyze a specific user's tweets.
    """
    print("Example: Analyzing user tweets")
    print("-" * 40)
    
    client = TwitterClient()
    analyzer = TweetAnalyzer()
    
    tweets = client.get_user_timeline_tweets("Twitter", count=10)
    
    if tweets:
        df = analyzer.tweets_to_data_frame(tweets)
        print(df[['text', 'likes', 'retweets']].head())
    else:
        print("No tweets retrieved")


def example_sentiment_analysis():
    """
    Example: Perform sentiment analysis on tweets.
    """
    print("Example: Sentiment Analysis")
    print("-" * 40)
    
    tweets = generate_mock_tweets(10)
    sentiment_analyzer = SentimentAnalyzer()
    
    for tweet in tweets:
        sentiment = sentiment_analyzer.analyze_tweet_sentiment(tweet)
        print(f"Tweet: {tweet['text'][:50]}...")
        print(f"  Polarity: {sentiment['polarity']:.3f}")
        print(f"  Category: {sentiment['category']}")


def example_engagement_metrics():
    """
    Example: Calculate engagement metrics.
    """
    print("Example: Engagement Metrics")
    print("-" * 40)
    
    tweets = generate_mock_tweets(20)
    analyzer = TweetAnalyzer()
    
    metrics = analyzer.get_engagement_metrics(
        analyzer.tweets_to_data_frame(tweets)
    )
    
    for key, value in metrics.items():
        print(f"{key}: {value}")


def example_batch_analysis():
    """
    Example: Complete batch analysis workflow.
    """
    print("Example: Complete Batch Analysis")
    print("-" * 40)
    
    tweets = generate_mock_tweets(30)
    
    tweet_analyzer = TweetAnalyzer()
    sentiment_analyzer = SentimentAnalyzer()
    
    df = tweet_analyzer.tweets_to_data_frame(tweets)
    sentiments = sentiment_analyzer.analyze_batch_sentiments(tweets)
    
    print(f"Total tweets: {len(tweets)}")
    print(f"DataFrame shape: {df.shape}")
    print(f"Sentiment summary: {sentiment_analyzer.get_sentiment_summary(sentiments)}")


if __name__ == "__main__":
    print("\n" + "=" * 50)
    print("Twitter Sentiment Analysis - Examples")
    print("=" * 50 + "\n")
    
    example_sentiment_analysis()
    print()
    example_engagement_metrics()
    print()
    example_batch_analysis()
