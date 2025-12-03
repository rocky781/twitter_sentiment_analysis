# Twitter Sentiment Analysis

A comprehensive project for analyzing Twitter data to determine sentiment using NLP Overview

This project demonstrates techniques.

## Project how to:
- Stream tweets in real-time using Twitter API
- Analyze tweet data (likes, retweets, text)
- Visualize tweet metrics over time
- Perform sentiment analysis on tweet content

## Prerequisites

- Python 3.8+
- Twitter Developer Account (for API access)
- See requirements.txt for dependencies

## Setup

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Set up Twitter API credentials:
   - Apply for a Twitter Developer Account
   - Create a Twitter Application
   - Copy `twitter_credentials.py.template` to `twitter_credentials.py`
   - Fill in your API keys

3. Run the project:
   ```
   python main.py
   ```

## Project Structure

- `twitter_credentials.py` - Twitter API authentication
- `twitter_client.py` - Twitter API client with Tweepy
- `tweepy_streamer.py` - Real-time tweet streaming
- `tweet_analyzer.py` - Tweet data analysis
- `sentiment_analyzer.py` - Sentiment analysis using NLP
- `visualize_data.py` - Data visualization
- `main.py` - Main entry point

## Note

This project was built following the freeCodeCamp.org tutorial on Twitter sentiment analysis.
Twitter API access requires a paid subscription for most use cases. The project includes
mock data for demonstration purposes.

## License

MIT License
