"""
Tweet Analyzer Module

This module provides a TweetAnalyzer class for analyzing tweet data.
It extracts various metrics from tweets and converts them to pandas
DataFrames for easier analysis.
"""

import pandas as pd
import numpy as np


class TweetAnalyzer:
    """
    A class for analyzing tweet data and extracting metrics.
    
    This class provides methods to:
    - Convert tweets to DataFrames
    - Extract engagement metrics (likes, retweets)
    - Calculate statistics
    - Analyze text content
    """
    
    def tweets_to_data_frame(self, tweets):
        """
        Convert a list of tweets to a pandas DataFrame.
        
        Args:
            tweets (list): List of tweet objects from Tweepy
            
        Returns:
            pandas.DataFrame: DataFrame containing tweet data
        """
        df = pd.DataFrame()
        
        if not tweets:
            return df
        
        df['id'] = [tweet.id for tweet in tweets]
        df['text'] = [tweet.text for tweet in tweets]
        df['len'] = [len(tweet.text) for tweet in tweets]
        df['date'] = [tweet.created_at for tweet in tweets]
        df['source'] = [tweet.source for tweet in tweets]
        df['likes'] = [tweet.favorite_count for tweet in tweets]
        df['retweets'] = [tweet.retweet_count for tweet in tweets]
        
        return df
    
    def get_average_tweet_length(self, tweets):
        """
        Calculate the average length of tweets.
        
        Args:
            tweets (list): List of tweet objects
            
        Returns:
            float: Average tweet length
        """
        total_length = sum(len(tweet.text) for tweet in tweets)
        return total_length / len(tweets) if tweets else 0
    
    def get_most_liked_tweet(self, tweets):
        """
        Find the tweet with the most likes.
        
        Args:
            tweets (list): List of tweet objects
            
        Returns:
            tuple: (tweet text, number of likes)
        """
        if not tweets:
            return None, 0
        
        max_likes = max(tweet.favorite_count for tweet in tweets)
        most_liked = [tweet for tweet in tweets 
                      if tweet.favorite_count == max_likes][0]
        return most_liked.text, max_likes
    
    def get_most_retweeted_tweet(self, tweets):
        """
        Find the tweet with the most retweets.
        
        Args:
            tweets (list): List of tweet objects
            
        Returns:
            tuple: (tweet text, number of retweets)
        """
        if not tweets:
            return None, 0
        
        max_retweets = max(tweet.retweet_count for tweet in tweets)
        most_retweeted = [tweet for tweet in tweets 
                          if tweet.retweet_count == max_retweets][0]
        return most_retweeted.text, max_retweets
    
    def get_timeline_likes_time_series(self, tweets):
        """
        Create a time series of likes for tweets.
        
        Args:
            tweets (list): List of tweet objects
            
        Returns:
            pandas.Series: Time series of likes indexed by date
        """
        if not tweets:
            return pd.Series()
        
        dates = [tweet.created_at for tweet in tweets]
        likes = [tweet.favorite_count for tweet in tweets]
        
        return pd.Series(likes, index=dates)
    
    def get_timeline_retweets_time_series(self, tweets):
        """
        Create a time series of retweets for tweets.
        
        Args:
            tweets (list): List of tweet objects
            
        Returns:
            pandas.Series: Time series of retweets indexed by date
        """
        if not tweets:
            return pd.Series()
        
        dates = [tweet.created_at for tweet in tweets]
        retweets = [tweet.retweet_count for tweet in tweets]
        
        return pd.Series(retweets, index=dates)
    
    def get_engagement_metrics(self, df):
        """
        Calculate overall engagement metrics from DataFrame.
        
        Args:
            df (pandas.DataFrame): DataFrame with tweet data
            
        Returns:
            dict: Dictionary of engagement metrics
        """
        if df.empty:
            return {}
        
        return {
            'total_tweets': len(df),
            'total_likes': df['likes'].sum(),
            'total_retweets': df['retweets'].sum(),
            'avg_likes': df['likes'].mean(),
            'avg_retweets': df['retweets'].mean(),
            'max_likes': df['likes'].max(),
            'max_retweets': df['retweets'].max()
        }
