#!/usr/bin/env python3
"""
Simple runner script for quick analysis.

This script provides a simple interface to run quick analyses
without command line arguments.
"""

from mock_data import generate_mock_tweets, get_mock_dataframe
from sentiment_analyzer import SentimentAnalyzer
from tweet_analyzer import TweetAnalyzer
import sys


def quick_analysis():
    """
    Run a quick analysis with mock data.
    """
    print("=" * 60)
    print("Quick Twitter Sentiment Analysis")
    print("=" * 60)
    
    print("\nGenerating mock tweets...")
    tweets = generate_mock_tweets(20)
    
    tweet_analyzer = TweetAnalyzer()
    sentiment_analyzer = SentimentAnalyzer()
    
    df = tweet_analyzer.tweets_to_data_frame(tweets)
    sentiments = sentiment_analyzer.analyze_batch_sentiments(tweets)
    
    print("\nTweet DataFrame:")
    print(df[['text', 'likes', 'retweets']].head())
    
    print("\nSentiment Summary:")
    summary = sentiment_analyzer.get_sentiment_summary(sentiments)
    print(f"  Total tweets: {summary['total_tweets']}")
    print(f"  Positive: {summary['positive']} ({summary['positive_pct']:.1f}%)")
    print(f"  Negative: {summary['negative']} ({summary['negative_pct']:.1f}%)")
    print(f"  Neutral: {summary['neutral']} ({summary['neutral_pct']:.1f}%)")
    print(f"  Average polarity: {summary['avg_polarity']:.3f}")
    
    print("\nEngagement Metrics:")
    metrics = tweet_analyzer.get_engagement_metrics(df)
    for key, value in metrics.items():
        print(f"  {key}: {value}")
    
    print("\n" + "=" * 60)
    print("Analysis complete!")
    print("=" * 60)


if __name__ == "__main__":
    quick_analysis()
