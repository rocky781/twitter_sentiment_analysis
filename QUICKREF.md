# Quick Reference

## CLI Commands

| Command | Description |
|---------|-------------|
| `python cli.py analyze-user <username>` | Analyze tweets from user |
| `python cli.py analyze-mock` | Analyze mock data |
| `python cli.py sentiment` | Run sentiment analysis |
| `python cli.py visualize` | Visualize data |
| `python cli.py wordcloud` | Generate word cloud |

## Python Usage

```python
from twitter_client import TwitterClient
from tweet_analyzer import TweetAnalyzer
from sentiment_analyzer import SentimentAnalyzer

# Get tweets
client = TwitterClient()
tweets = client.get_user_timeline_tweets("username", 10)

# Analyze
analyzer = TweetAnalyzer()
df = analyzer.tweets_to_data_frame(tweets)

# Sentiment
sentiment_analyzer = SentimentAnalyzer()
sentiments = sentiment_analyzer.analyze_batch_sentiments(tweets)
```

## Key Classes

- `TwitterClient` - API interaction
- `TweetAnalyzer` - Data analysis
- `SentimentAnalyzer` - NLP sentiment
- `TweetStreamer` - Real-time streaming

## Files

- `main.py` - Interactive menu
- `cli.py` - Command line interface
- `run.py` - Quick analysis
- `examples.py` - Usage examples
