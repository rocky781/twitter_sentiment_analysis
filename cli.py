"""
Command Line Interface for Twitter Sentiment Analysis

This module provides a CLI for running different analysis tasks.
"""

import argparse
import sys

from twitter_client import TwitterClient
from tweet_analyzer import TweetAnalyzer
from sentiment_analyzer import SentimentAnalyzer
from mock_data import (
    generate_mock_tweets,
    get_mock_dataframe,
    get_sample_tweets_for_sentiment
)
from visualize_data import (
    plot_sentiment_distribution,
    plot_polarity_histogram,
    plot_engagement_time_series,
    plot_engagement_metrics
)
from wordcloud_generator import generate_wordcloud_from_tweets
from utils import save_to_json, save_to_csv


def analyze_user_command(args):
    """
    Handle analyze-user command.
    
    Args:
        args: Parsed command line arguments
    """
    username = args.username
    count = args.count
    
    print(f"Analyzing tweets from @{username}...")
    
    try:
        client = TwitterClient()
        tweets = client.get_user_timeline_tweets(username, count)
        
        if not tweets:
            print("No tweets found")
            return
        
        analyzer = TweetAnalyzer()
        df = analyzer.tweets_to_data_frame(tweets)
        
        print(f"Retrieved {len(tweets)} tweets")
        print(df.head())
        
        if args.save_json:
            save_to_json(df.to_dict(), f"{username}_tweets.json")
        
        if args.save_csv:
            save_to_csv(df.to_dict('records'), f"{username}_tweets.csv")
        
    except Exception as e:
        print(f"Error: {e}")
        print("Falling back to mock data...")
        analyze_mock_command(args)


def analyze_mock_command(args):
    """
    Handle analyze-mock command.
    
    Args:
        args: Parsed command line arguments
    """
    count = args.count
    
    print("Using mock data for analysis...")
    
    tweets = generate_mock_tweets(count)
    analyzer = TweetAnalyzer()
    df = analyzer.tweets_to_data_frame(tweets)
    
    print(f"Generated {len(tweets)} mock tweets")
    print(df.head())
    
    metrics = analyzer.get_engagement_metrics(df)
    print("\nEngagement Metrics:")
    for key, value in metrics.items():
        print(f"  {key}: {value}")
    
    if args.save_json:
        save_to_json(df.to_dict(), "mock_tweets.json")
    
    if args.save_csv:
        save_to_csv(df.to_dict('records'), "mock_tweets.csv")


def sentiment_command(args):
    """
    Handle sentiment command.
    
    Args:
        args: Parsed command line arguments
    """
    if args.use_mock:
        tweets = generate_mock_tweets(args.count)
    else:
        try:
            client = TwitterClient()
            tweets = client.get_user_timeline_tweets(args.username, args.count)
        except:
            print("Could not access Twitter API, using mock data")
            tweets = generate_mock_tweets(args.count)
    
    analyzer = SentimentAnalyzer()
    sentiments = analyzer.analyze_batch_sentiments(tweets)
    
    summary = analyzer.get_sentiment_summary(sentiments)
    
    print("\nSentiment Summary:")
    for key, value in summary.items():
        if isinstance(value, float):
            print(f"  {key}: {value:.2f}")
        else:
            print(f"  {key}: {value}")
    
    if args.visualize:
        plot_sentiment_distribution(sentiments)
        plot_polarity_histogram(sentiments)


def visualize_command(args):
    """
    Handle visualize command.
    
    Args:
        args: Parsed command line arguments
    """
    if args.use_mock:
        tweets = generate_mock_tweets(args.count)
    else:
        try:
            client = TwitterClient()
            tweets = client.get_user_timeline_tweets(args.username, args.count)
        except:
            print("Could not access Twitter API, using mock data")
            tweets = generate_mock_tweets(args.count)
    
    analyzer = TweetAnalyzer()
    df = analyzer.tweets_to_data_frame(tweets)
    metrics = analyzer.get_engagement_metrics(df)
    
    plot_engagement_time_series(df)
    plot_engagement_metrics(metrics)


def wordcloud_command(args):
    """
    Handle wordcloud command.
    
    Args:
        args: Parsed command line arguments
    """
    if args.use_mock:
        tweets = generate_mock_tweets(args.count)
    else:
        try:
            client = TwitterClient()
            tweets = client.get_user_timeline_tweets(args.username, args.count)
        except:
            print("Could not access Twitter API, using mock data")
            tweets = generate_mock_tweets(args.count)
    
    generate_wordcloud_from_tweets(tweets)


def main():
    """Main CLI function."""
    parser = argparse.ArgumentParser(
        description="Twitter Sentiment Analysis CLI"
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Command to run')
    
    user_parser = subparsers.add_parser('analyze-user', help='Analyze user tweets')
    user_parser.add_argument('username', help='Twitter username')
    user_parser.add_argument('--count', type=int, default=50, help='Number of tweets')
    user_parser.add_argument('--save-json', action='store_true', help='Save to JSON')
    user_parser.add_argument('--save-csv', action='store_true', help='Save to CSV')
    
    mock_parser = subparsers.add_parser('analyze-mock', help='Analyze mock data')
    mock_parser.add_argument('--count', type=int, default=50, help='Number of tweets')
    mock_parser.add_argument('--save-json', action='store_true', help='Save to JSON')
    mock_parser.add_argument('--save-csv', action='store_true', help='Save to CSV')
    
    sentiment_parser = subparsers.add_parser('sentiment', help='Run sentiment analysis')
    sentiment_parser.add_argument('--username', help='Twitter username')
    sentiment_parser.add_argument('--count', type=int, default=50, help='Number of tweets')
    sentiment_parser.add_argument('--use-mock', action='store_true', help='Use mock data')
    sentiment_parser.add_argument('--visualize', action='store_true', help='Show visualizations')
    
    vis_parser = subparsers.add_parser('visualize', help='Visualize data')
    vis_parser.add_argument('--username', help='Twitter username')
    vis_parser.add_argument('--count', type=int, default=50, help='Number of tweets')
    vis_parser.add_argument('--use-mock', action='store_true', help='Use mock data')
    
    wc_parser = subparsers.add_parser('wordcloud', help='Generate word cloud')
    wc_parser.add_argument('--username', help='Twitter username')
    wc_parser.add_argument('--count', type=int, default=50, help='Number of tweets')
    wc_parser.add_argument('--use-mock', action='store_true', help='Use mock data')
    
    args = parser.parse_args()
    
    if args.command == 'analyze-user':
        analyze_user_command(args)
    elif args.command == 'analyze-mock':
        analyze_mock_command(args)
    elif args.command == 'sentiment':
        sentiment_command(args)
    elif args.command == 'visualize':
        visualize_command(args)
    elif args.command == 'wordcloud':
        wordcloud_command(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
