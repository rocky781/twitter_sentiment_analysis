"""
Mock Data Module

This module provides mock tweet data for demonstration purposes.
Since Twitter API now requires a paid subscription, this module
provides sample data to test the analysis pipeline.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random


def generate_mock_tweets(count=50, user_name="sample_user"):
    """
    Generate mock tweet data for testing.
    
    Args:
        count (int): Number of tweets to generate
        user_name (str): Username to attribute tweets to
        
    Returns:
        list: List of mock tweet dictionaries
    """
    positive_texts = [
        "Great news! Excited to announce our new product launch!",
        "Thank you all for the amazing support! Love this community!",
        "Had a wonderful day meeting fans at the conference!",
        "So grateful for all the positive feedback we're receiving!",
        "This is absolutely fantastic! Can't wait to share more!",
        "Celebrating our team's success today! You all are amazing!",
        "Love seeing everyone come together for this great cause!",
        "Incredible experience at the event today! Inspiring!",
        "Proud to be part of this amazing journey with all of you!",
        "What an wonderful announcement! Thank you for your support!"
    ]
    
    negative_texts = [
        "Very disappointed with the service. Expected much better.",
        "This is frustrating. Not happy with the outcome at all.",
        "So sorry to hear about the delay. This is unacceptable.",
        "Not satisfied with the recent changes. Needs improvement.",
        "Extremely frustrated right now. This needs to be addressed.",
        "Disappointed to see this happen. Very let down.",
        "This is not acceptable. We need to do better.",
        "Frustrated with the lack of progress on this issue.",
        "Very upset about the way this was handled. Poor service.",
        "Disappointed but not surprised. This needs to change."
    ]
    
    neutral_texts = [
        "The meeting is scheduled for next week.",
        "We will share more details soon.",
        "Please check the website for updates.",
        "The report will be available on Friday.",
        "Thank you for your patience.",
        "We are working on resolving this issue.",
        "More information will be provided shortly.",
        "The event will take place as planned.",
        "Please contact support for assistance.",
        "Follow us for regular updates."
    ]
    
    tweets = []
    base_date = datetime.now()
    
    for i in range(count):
        sentiment_choice = random.random()
        
        if sentiment_choice < 0.4:
            text = random.choice(positive_texts)
        elif sentiment_choice < 0.7:
            text = random.choice(negative_texts)
        else:
            text = random.choice(neutral_texts)
        
        days_ago = random.randint(0, 30)
        created_at = base_date - timedelta(days=days_ago, 
                                           hours=random.randint(0, 23),
                                           minutes=random.randint(0, 59))
        
        tweet = {
            'id': 1000000 + i,
            'text': text,
            'created_at': created_at,
            'user': {'screen_name': user_name},
            'favorite_count': random.randint(0, 500),
            'retweet_count': random.randint(0, 200),
            'source': 'Twitter for iPhone'
        }
        
        tweets.append(tweet)
    
    return tweets


def get_mock_dataframe():
    """
    Get a pandas DataFrame with mock tweet data.
    
    Returns:
        pandas.DataFrame: DataFrame with mock tweets
    """
    tweets = generate_mock_tweets(50)
    
    df = pd.DataFrame()
    df['id'] = [t['id'] for t in tweets]
    df['text'] = [t['text'] for t in tweets]
    df['date'] = [t['created_at'] for t in tweets]
    df['source'] = [t['source'] for t in tweets]
    df['likes'] = [t['favorite_count'] for t in tweets]
    df['retweets'] = [t['retweet_count'] for t in tweets]
    df['user'] = [t['user']['screen_name'] for t in tweets]
    
    return df


def get_sample_tweets_for_sentiment():
    """
    Get sample tweets with varied sentiment for testing.
    
    Returns:
        list: List of tweet dictionaries with different sentiments
    """
    sample_tweets = [
        "This product is absolutely amazing! Best purchase ever!",
        "I'm so happy with the results! Thank you!",
        "Great experience overall. Highly recommend!",
        "Love the new features! Very impressed!",
        "Wonderful service! You guys are the best!",
        "This is terrible. Complete waste of money.",
        "Very disappointed. Not what I expected at all.",
        "Poor quality. Would not recommend to anyone.",
        "Awful experience. Very unhappy with this.",
        "Disappointed. This needs serious improvement.",
        "The service was okay. Nothing special.",
        "Received the package as expected.",
        "The update is available now.",
        "Please check the website for details.",
        "Thank you for contacting support."
    ]
    
    class MockTweet:
        def __init__(self, text):
            self.text = text
    
    return [MockTweet(text) for text in sample_tweets]


def get_mock_sentiments(count=50):
    """
    Generate mock sentiment analysis results.
    
    Args:
        count (int): Number of sentiments to generate
        
    Returns:
        list: List of sentiment dictionaries
    """
    sentiments = []
    
    for i in range(count):
        polarity = random.uniform(-1, 1)
        
        if polarity > 0.1:
            category = 'positive'
        elif polarity < -0.1:
            category = 'negative'
        else:
            category = 'neutral'
        
        subjectivity = random.uniform(0, 1)
        
        sentiments.append({
            'polarity': polarity,
            'subjectivity': subjectivity,
            'category': category
        })
    
    return sentiments


def get_mock_engagement_metrics():
    """
    Get mock engagement metrics for demonstration.
    
    Returns:
        dict: Dictionary of engagement metrics
    """
    return {
        'total_tweets': 50,
        'total_likes': 12500,
        'total_retweets': 4200,
        'avg_likes': 250.0,
        'avg_retweets': 84.0,
        'max_likes': 1250,
        'max_retweets': 580
    }
