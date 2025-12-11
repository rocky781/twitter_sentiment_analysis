"""
Twitter API Client Module

This module provides a TwitterClient class for interacting with Twitter's API
using Tweepy library. It handles authentication and provides methods for
accessing various Twitter data endpoints.
"""

import tweepy
import twitter_credentials


class TwitterClient:
    """
    A client class for accessing Twitter API through Tweepy.
    
    This class handles Twitter authentication and provides methods to:
    - Get user timeline tweets
    - Get user friends (followers/following)
    - Get home timeline tweets
    - Search for tweets
    """
    
    def __init__(self):
        """
        Initialize the Twitter client with API authentication.
        
        Uses OAuth 1.0a User Context for authentication.
        """
        self.auth = self._get_authentication()
        self.api = tweepy.API(self.auth, wait_on_rate_limit=True)
    
    def _get_authentication(self):
        """
        Authenticate with Twitter API using OAuth 1.0a.
        
        Returns:
            tweepy.OAuth1UserHandler: Authentication handler
        """
        auth = tweepy.OAuth1UserHandler(
            twitter_credentials.TWITTER_API_KEY,
            twitter_credentials.TWITTER_API_SECRET,
            twitter_credentials.TWITTER_ACCESS_TOKEN,
            twitter_credentials.TWITTER_ACCESS_TOKEN_SECRET
        )
        return auth
    
    def get_user_timeline_tweets(self, user_name, count=20):
        """
        Get tweets from a specific user's timeline.
        
        Args:
            user_name (str): Twitter username (without @)
            count (int): Number of tweets to retrieve (default 20)
            
        Returns:
            list: List of tweets from the user's timeline
        """
        tweets = []
        try:
            for tweet in tweepy.Cursor(self.api.user_timeline, 
                                        screen_name=user_name, 
                                        count=count).items(count):
                tweets.append(tweet)
        except tweepy.TweepyException as e:
            print(f"Error getting user timeline: {e}")
        return tweets
    
    def get_user_friends(self, user_name, count=20):
        """
        Get friends (people the user follows) for a specific user.
        
        Args:
            user_name (str): Twitter username
            count (int): Number of friends to retrieve
            
        Returns:
            list: List of friends
        """
        friends = []
        try:
            for friend in tweepy.Cursor(self.api.get_friends, 
                                        screen_name=user_name).items(count):
                friends.append(friend)
        except tweepy.TweepyException as e:
            print(f"Error getting friends: {e}")
        return friends
    
    def get_home_timeline_tweets(self, count=20):
        """
        Get tweets from the authenticated user's home timeline.
        
        Args:
            count (int): Number of tweets to retrieve
            
        Returns:
            list: List of tweets from home timeline
        """
        tweets = []
        try:
            for tweet in tweepy.Cursor(self.api.home_timeline).items(count):
                tweets.append(tweet)
        except tweepy.TweepyException as e:
            print(f"Error getting home timeline: {e}")
        return tweets
    
    def search_tweets(self, query, count=20):
        """
        Search for tweets matching a query string.
        
        Args:
            query (str): Search query
            count (int): Number of tweets to retrieve
            
        Returns:
            list: List of matching tweets
        """
        tweets = []
        try:
            for tweet in tweepy.Cursor(self.api.search_tweets, 
                                        q=query).items(count):
                tweets.append(tweet)
        except tweepy.TweepyException as e:
            print(f"Error searching tweets: {e}")
        return tweets
