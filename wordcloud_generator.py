"""
Word Cloud Generator Module

This module provides functions for generating word clouds from tweet text.
"""

from wordcloud import WordCloud
import matplotlib.pyplot as plt
import re


def clean_text_for_wordcloud(text):
    """
    Clean text for word cloud generation.
    
    Args:
        text (str): Raw text
        
    Returns:
        str: Cleaned text
    """
    cleaned = re.sub(r'http\S+|www\S+|https\S+', '', text)
    cleaned = re.sub(r'@\w+', '', cleaned)
    cleaned = re.sub(r'#(\w+)', r'\1', cleaned)
    cleaned = re.sub(r'[^\w\s]', '', cleaned)
    cleaned = re.sub(r'\d+', '', cleaned)
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()
    
    stopwords = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 
                 'to', 'for', 'of', 'is', 'are', 'was', 'were', 'be', 
                 'been', 'being', 'have', 'has', 'had', 'do', 'does', 
                 'did', 'will', 'would', 'could', 'should', 'may', 'might',
                 'must', 'shall', 'can', 'this', 'that', 'these', 'those',
                 'i', 'you', 'he', 'she', 'it', 'we', 'they', 'me', 'him',
                 'her', 'us', 'them', 'my', 'your', 'his', 'its', 'our', 
                 'their', 'what', 'which', 'who', 'whom', 'where', 'when',
                 'why', 'how', 'all', 'each', 'every', 'both', 'few', 'more',
                 'most', 'other', 'some', 'such', 'no', 'nor', 'not', 'only',
                 'own', 'same', 'so', 'than', 'too', 'very', 'just', 'also'}
    
    words = [word for word in cleaned.lower().split() 
             if word not in stopwords and len(word) > 2]
    
    return ' '.join(words)


def generate_wordcloud(text, save_path=None):
    """
    Generate and display a word cloud from text.
    
    Args:
        text (str): Text to generate word cloud from
        save_path (str): Optional path to save the image
    """
    cleaned_text = clean_text_for_wordcloud(text)
    
    if not cleaned_text:
        print("No text available for word cloud")
        return
    
    wordcloud = WordCloud(
        width=800,
        height=400,
        background_color='white',
        max_words=100,
        colormap='viridis',
        min_font_size=10,
        max_font_size=100,
        random_state=42
    ).generate(cleaned_text)
    
    plt.figure(figsize=(12, 6))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.title('Word Cloud from Tweets', fontsize=16, fontweight='bold')
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Word cloud saved to {save_path}")
    
    plt.show()


def generate_wordcloud_from_tweets(tweets, save_path=None):
    """
    Generate word cloud from a list of tweets.
    
    Args:
        tweets (list): List of tweet objects or strings
        save_path (str): Optional path to save the image
    """
    all_text = ""
    
    for tweet in tweets:
        if hasattr(tweet, 'text'):
            all_text += tweet.text + " "
        else:
            all_text += str(tweet) + " "
    
    generate_wordcloud(all_text, save_path)


def generate_sentiment_wordclouds(tweets, sentiments):
    """
    Generate separate word clouds for positive and negative tweets.
    
    Args:
        tweets (list): List of tweet objects
        sentiments (list): List of sentiment dictionaries
    """
    positive_text = ""
    negative_text = ""
    neutral_text = ""
    
    for tweet, sentiment in zip(tweets, sentiments):
        text = tweet.text if hasattr(tweet, 'text') else str(tweet)
        
        if sentiment['category'] == 'positive':
            positive_text += text + " "
        elif sentiment['category'] == 'negative':
            negative_text += text + " "
        else:
            neutral_text += " "
    
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    
    if positive_text:
        cleaned = clean_text_for_wordcloud(positive_text)
        if cleaned:
            wc = WordCloud(width=400, height=200, background_color='white',
                          colormap='Greens').generate(cleaned)
            axes[0].imshow(wc, interpolation='bilinear')
    
    axes[0].axis('off')
    axes[0].set_title('Positive Tweets', fontsize=12, fontweight='bold')
    
    if neutral_text:
        cleaned = clean_text_for_wordcloud(neutral_text)
        if cleaned:
            wc = WordCloud(width=400, height=200, background_color='white',
                          colormap='Greys').generate(cleaned)
            axes[1].imshow(wc, interpolation='bilinear')
    
    axes[1].axis('off')
    axes[1].set_title('Neutral Tweets', fontsize=12, fontweight='bold')
    
    if negative_text:
        cleaned = clean_text_for_wordcloud(negative_text)
        if cleaned:
            wc = WordCloud(width=400, height=200, background_color='white',
                          colormap='Reds').generate(cleaned)
            axes[2].imshow(wc, interpolation='bilinear')
    
    axes[2].axis('off')
    axes[2].set_title('Negative Tweets', fontsize=12, fontweight='bold')
    
    plt.tight_layout()
    plt.show()
