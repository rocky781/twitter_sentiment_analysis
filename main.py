"""
Main Entry Point for Twitter Sentiment Analysis

This script demonstrates the complete Twitter sentiment analysis pipeline
using either real Twitter API data or mock data for testing.
"""

from twitter_client import TwitterClient
from tweet_analyzer import TweetAnalyzer
from sentiment_analyzer import SentimentAnalyzer
from visualize_data import (
    plot_sentiment_distribution,
    plot_polarity_histogram,
    plot_engagement_time_series,
    plot_likes_vs_retweets,
    plot_engagement_metrics
)
from mock_data import (
    generate_mock_tweets,
    get_mock_dataframe,
    get_sample_tweets_for_sentiment,
    get_mock_sentiments,
    get_mock_engagement_metrics
)


def analyze_with_mock_data():
    """
    Run sentiment analysis using mock data.
    
    This is useful for testing when Twitter API is not available.
    """
    print("=" * 60)
    print("Twitter Sentiment Analysis - Using Mock Data")
    print("=" * 60)
    
    print("\n[1] Generating mock tweets...")
    tweets = generate_mock_tweets(50, user_name="demo_user")
    print(f"Generated {len(tweets)} mock tweets")
    
    analyzer = TweetAnalyzer()
    df = analyzer.tweets_to_data_frame(tweets)
    print(f"\n[2] Created DataFrame with {len(df)} tweets")
    print(df.head())
    
    print("\n[3] Calculating engagement metrics...")
    metrics = analyzer.get_engagement_metrics(df)
    for key, value in metrics.items():
        print(f"   {key}: {value}")
    
    print("\n[4] Performing sentiment analysis...")
    sentiment_analyzer = SentimentAnalyzer()
    sentiments = sentiment_analyzer.analyze_batch_sentiments(tweets)
    
    print("\n[5] Sentiment summary:")
    summary = sentiment_analyzer.get_sentiment_summary(sentiments)
    for key, value in summary.items():
        if isinstance(value, float):
            print(f"   {key}: {value:.2f}")
        else:
            print(f"   {key}: {value}")
    
    print("\n[6] Generating visualizations...")
    plot_sentiment_distribution(sentiments)
    plot_polarity_histogram(sentiments)
    plot_engagement_time_series(df)
    plot_likes_vs_retweets(df)
    plot_engagement_metrics(metrics)
    
    print("\n[7] Analysis complete!")
    print("=" * 60)


def analyze_user_tweets(user_name, count=50):
    """
    Analyze tweets from a specific Twitter user.
    
    Args:
        user_name (str): Twitter username (without @)
        count (int): Number of tweets to retrieve
    """
    print("=" * 60)
    print(f"Analyzing tweets from @{user_name}")
    print("=" * 60)
    
    print("\n[1] Connecting to Twitter API...")
    twitter_client = TwitterClient()
    
    print(f"\n[2] Fetching {count} tweets from @{user_name}...")
    tweets = twitter_client.get_user_timeline_tweets(user_name, count)
    
    if not tweets:
        print("No tweets found or API error occurred.")
        print("Using mock data instead...")
        analyze_with_mock_data()
        return
    
    print(f"Retrieved {len(tweets)} tweets")
    
    analyzer = TweetAnalyzer()
    df = analyzer.tweets_to_data_frame(tweets)
    print(f"\n[3] Created DataFrame with {len(df)} tweets")
    print(df.head())
    
    print("\n[4] Calculating engagement metrics...")
    metrics = analyzer.get_engagement_metrics(df)
    for key, value in metrics.items():
        print(f"   {key}: {value}")
    
    print("\n[5] Performing sentiment analysis...")
    sentiment_analyzer = SentimentAnalyzer()
    sentiments = sentiment_analyzer.analyze_batch_sentiments(tweets)
    
    print("\n[6] Sentiment summary:")
    summary = sentiment_analyzer.get_sentiment_summary(sentiments)
    for key, value in summary.items():
        if isinstance(value, float):
            print(f"   {key}: {value:.2f}")
        else:
            print(f"   {key}: {value}")
    
    print("\n[7] Generating visualizations...")
    try:
        plot_sentiment_distribution(sentiments)
        plot_polarity_histogram(sentiments)
        plot_engagement_time_series(df)
        plot_likes_vs_retweets(df)
        plot_engagement_metrics(metrics)
    except Exception as e:
        print(f"Visualization error: {e}")
    
    print("\n[8] Analysis complete!")
    print("=" * 60)


def demo_sentiment_analysis():
    """
    Demonstrate sentiment analysis on sample texts.
    """
    print("=" * 60)
    print("Sentiment Analysis Demo")
    print("=" * 60)
    
    sample_tweets = get_sample_tweets_for_sentiment()
    analyzer = SentimentAnalyzer()
    
    print("\nAnalyzing sample tweets:\n")
    
    for tweet in sample_tweets:
        polarity = analyzer.get_sentiment_polarity(tweet.text)
        subjectivity = analyzer.get_sentiment_subjectivity(tweet.text)
        category = analyzer.get_sentiment_category(polarity)
        
        print(f"Text: {tweet.text[:50]}...")
        print(f"   Polarity: {polarity:.3f}")
        print(f"   Subjectivity: {subjectivity:.3f}")
        print(f"   Category: {category}")
        print()
    
    sentiments = analyzer.analyze_batch_sentiments(sample_tweets)
    summary = analyzer.get_sentiment_summary(sentiments)
    
    print("\nSummary:")
    print(f"   Positive: {summary.get('positive', 0)} ({summary.get('positive_pct', 0):.1f}%)")
    print(f"   Negative: {summary.get('negative', 0)} ({summary.get('negative_pct', 0):.1f}%)")
    print(f"   Neutral: {summary.get('neutral', 0)} ({summary.get('neutral_pct', 0):.1f}%)")
    print("=" * 60)


def main():
    """
    Main function to run the sentiment analysis.
    """
    print("\nTwitter Sentiment Analysis")
    print("=" * 60)
    print("1. Run with mock data (recommended for testing)")
    print("2. Analyze specific Twitter user (requires API credentials)")
    print("3. Run sentiment demo")
    print("=" * 60)
    
    choice = input("Enter choice (1/2/3): ").strip()
    
    if choice == "1":
        analyze_with_mock_data()
    elif choice == "2":
        user_name = input("Enter Twitter username (without @): ").strip()
        count = input("Number of tweets [default 50]: ").strip()
        count = int(count) if count else 50
        analyze_user_tweets(user_name, count)
    elif choice == "3":
        demo_sentiment_analysis()
    else:
        print("Invalid choice. Running with mock data...")
        analyze_with_mock_data()


if __name__ == "__main__":
    main()
