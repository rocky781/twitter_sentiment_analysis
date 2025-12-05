"""
Configuration Module

This module contains configuration settings for the project.
"""

# Project settings
PROJECT_NAME = "Twitter Sentiment Analysis"
VERSION = "1.0.0"

# API settings
TWITTER_API_VERSION = "v2"
RATE_LIMIT_WAIT = True
RATE_LIMIT_DELAY = 15

# Analysis settings
DEFAULT_TWEET_COUNT = 50
MAX_TWEET_COUNT = 200

# Sentiment analysis settings
POLARITY_THRESHOLD = 0.1
SUBJECTIVITY_THRESHOLD = 0.5

# Visualization settings
FIGURE_SIZE = (10, 6)
DPI = 300
SAVE_FIGURES = False

# Word cloud settings
WORDCLOUD_WIDTH = 800
WORDCLOUD_HEIGHT = 400
WORDCLOUD_MAX_WORDS = 100

# Output settings
OUTPUT_DIR = "output"
DATA_DIR = "data"
