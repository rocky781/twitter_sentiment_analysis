"""
Tweepy Streamer Module

This module provides a Streamer class for streaming tweets in real-time
using Twitter's Streaming API through Tweepy.
"""

import tweepy
import twitter_credentials
import json


class TweetStreamer(tweepy.Stream):
    """
    A class for streaming tweets in real-time based on keywords.
    
    This class extends tweepy.Stream to handle real-time tweet streaming.
    It can filter tweets by keywords and store them to a file.
    """
    
    def __init__(self, api_key, api_secret, access_token, access_token_secret):
        """
        Initialize the streamer with API credentials.
        
        Args:
            api_key (str): Twitter API key
            api_secret (str): Twitter API secret
            access_token (str): Twitter access token
            access_token_secret (str): Twitter access token secret
        """
        super().__init__(api_key, api_secret, access_token, access_token_secret)
        self.tweets = []
    
    def on_status(self, status):
        """
        Handle incoming status (tweet) from the stream.
        
        Args:
            status: Status object from Twitter API
        """
        self.tweets.append(status)
        
        print(f"Tweet received: {status.text[:50]}...")
        
        if len(self.tweets) >= self.tweet_count_limit:
            return False
    
    def on_error(self, status_code):
        """
        Handle errors from the stream.
        
        Args:
            status_code (int): HTTP status code
            
        Returns:
            bool: False to stop streaming
        """
        print(f"Error: {status_code}")
        return False
    
    def on_timeout(self):
        """
        Handle timeout from the stream.
        
        Returns:
            bool: False to stop streaming
        """
        print("Timeout occurred")
        return False
    
    def stream_tweets(self, keywords, tweet_count_limit=100):
        """
        Stream tweets matching the given keywords.
        
        Args:
            keywords (list): List of keywords to filter tweets
            tweet_count_limit (int): Maximum number of tweets to collect
        """
        self.tweet_count_limit = tweet_count_limit
        self.tweets = []
        
        print(f"Starting stream for keywords: {keywords}")
        print(f"Will collect up to {tweet_count_limit} tweets")
        
        try:
            self.filter(track=keywords)
        except KeyboardInterrupt:
            print("\nStreaming stopped by user")
        except Exception as e:
            print(f"Stream error: {e}")
        
        return self.tweets
    
    def stream_user_tweets(self, user_id, tweet_count_limit=100):
        """
        Stream tweets from a specific user.
        
        Args:
            user_id (int or str): Twitter user ID or screen name
            tweet_count_limit (int): Maximum number of tweets to collect
        """
        self.tweet_count_limit = tweet_count_limit
        self.tweets = []
        
        print(f"Streaming tweets from user: {user_id}")
        
        try:
            self.filter(follow=[str(user_id)])
        except KeyboardInterrupt:
            print("\nStreaming stopped by user")
        except Exception as e:
            print(f"Stream error: {e}")
        
        return self.tweets
    
    def save_tweets_to_json(self, filename="streamed_tweets.json"):
        """
        Save collected tweets to a JSON file.
        
        Args:
            filename (str): Output filename
        """
        tweets_data = []
        
        for tweet in self.tweets:
            tweet_dict = {
                'id': tweet.id,
                'text': tweet.text,
                'created_at': str(tweet.created_at),
                'user': tweet.user.screen_name,
                'likes': tweet.favorite_count,
                'retweets': tweet.retweet_count
            }
            tweets_data.append(tweet_dict)
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(tweets_data, f, indent=2, ensure_ascii=False)
        
        print(f"Saved {len(tweets_data)} tweets to {filename}")
        
        return filename
    
    def get_tweets_text(self):
        """
        Get list of all tweet texts.
        
        Returns:
            list: List of tweet text strings
        """
        return [tweet.text for tweet in self.tweets]


def create_streamer():
    """
    Create a TweetStreamer instance with credentials.
    
    Returns:
        TweetStreamer: Configured streamer instance
    """
    streamer = TweetStreamer(
        twitter_credentials.TWITTER_API_KEY,
        twitter_credentials.TWITTER_API_SECRET,
        twitter_credentials.TWITTER_ACCESS_TOKEN,
        twitter_credentials.TWITTER_ACCESS_TOKEN_SECRET
    )
    return streamer
