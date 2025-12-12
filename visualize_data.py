"""
Data Visualization Module

This module provides functions for visualizing tweet data and sentiment
analysis results using Matplotlib and Seaborn.
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np


# Set the style for plots
sns.set_style('whitegrid')
plt.style.use('seaborn-v0_8-whitegrid')


def plot_sentiment_distribution(sentiments, save_path=None):
    """
    Plot the distribution of sentiment categories.
    
    Args:
        sentiments (list): List of sentiment dictionaries
        save_path (str): Optional path to save the figure
    """
    if not sentiments:
        return
    
    categories = [s['category'] for s in sentiments]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    category_counts = pd.Series(categories).value_counts()
    colors = {'positive': '#2ecc71', 'negative': '#e74c3c', 'neutral': '#95a5a6'}
    bar_colors = [colors[cat] for cat in category_counts.index]
    
    ax.bar(category_counts.index, category_counts.values, color=bar_colors)
    ax.set_xlabel('Sentiment Category', fontsize=12)
    ax.set_ylabel('Number of Tweets', fontsize=12)
    ax.set_title('Sentiment Distribution', fontsize=14, fontweight='bold')
    
    for i, (cat, count) in enumerate(category_counts.items()):
        ax.text(i, count + 0.5, str(count), ha='center', fontsize=11)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    
    plt.show()


def plot_polarity_histogram(sentiments, save_path=None):
    """
    Plot a histogram of polarity scores.
    
    Args:
        sentiments (list): List of sentiment dictionaries
        save_path (str): Optional path to save the figure
    """
    if not sentiments:
        return
    
    polarities = [s['polarity'] for s in sentiments]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    ax.hist(polarities, bins=20, color='#3498db', edgecolor='white', alpha=0.8)
    ax.axvline(x=0, color='red', linestyle='--', linewidth=2, label='Neutral')
    ax.set_xlabel('Polarity Score', fontsize=12)
    ax.set_ylabel('Frequency', fontsize=12)
    ax.set_title('Polarity Distribution', fontsize=14, fontweight='bold')
    ax.legend()
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    
    plt.show()


def plot_engagement_time_series(df, save_path=None):
    """
    Plot engagement metrics over time.
    
    Args:
        df (pandas.DataFrame): DataFrame with tweet data
        save_path (str): Optional path to save the figure
    """
    if df.empty:
        return
    
    df_sorted = df.sort_values('date')
    
    fig, axes = plt.subplots(2, 1, figsize=(12, 10))
    
    axes[0].plot(df_sorted['date'], df_sorted['likes'], 
                 marker='o', linestyle='-', color='#3498db', markersize=4)
    axes[0].set_xlabel('Date', fontsize=12)
    axes[0].set_ylabel('Number of Likes', fontsize=12)
    axes[0].set_title('Likes Over Time', fontsize=14, fontweight='bold')
    axes[0].tick_params(axis='x', rotation=45)
    
    axes[1].plot(df_sorted['date'], df_sorted['retweets'], 
                 marker='o', linestyle='-', color='#e74c3c', markersize=4)
    axes[1].set_xlabel('Date', fontsize=12)
    axes[1].set_ylabel('Number of Retweets', fontsize=12)
    axes[1].set_title('Retweets Over Time', fontsize=14, fontweight='bold')
    axes[1].tick_params(axis='x', rotation=45)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    
    plt.show()


def plot_likes_vs_retweets(df, save_path=None):
    """
    Plot likes vs retweets scatter plot.
    
    Args:
        df (pandas.DataFrame): DataFrame with tweet data
        save_path (str): Optional path to save the figure
    """
    if df.empty:
        return
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    ax.scatter(df['likes'], df['retweets'], alpha=0.6, 
               c='#9b59b6', edgecolors='white', s=50)
    
    ax.set_xlabel('Number of Likes', fontsize=12)
    ax.set_ylabel('Number of Retweets', fontsize=12)
    ax.set_title('Likes vs Retweets', fontsize=14, fontweight='bold')
    
    z = np.polyfit(df['likes'], df['retweets'], 1)
    p = np.poly1d(z)
    ax.plot(df['likes'].sort_values(), p(df['likes'].sort_values()), 
            "r--", alpha=0.8, label='Trend line')
    ax.legend()
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    
    plt.show()


def plot_sentiment_pie_chart(sentiments, save_path=None):
    """
    Plot sentiment distribution as a pie chart.
    
    Args:
        sentiments (list): List of sentiment dictionaries
        save_path (str): Optional path to save the figure
    """
    if not sentiments:
        return
    
    categories = [s['category'] for s in sentiments]
    category_counts = pd.Series(categories).value_counts()
    
    fig, ax = plt.subplots(figsize=(8, 8))
    
    colors = ['#2ecc71', '#95a5a6', '#e74c3c']
    explode = (0.05, 0, 0.05)
    
    ax.pie(category_counts.values, labels=category_counts.index, 
           autopct='%1.1f%%', colors=colors, explode=explode,
           shadow=True, startangle=90)
    ax.set_title('Sentiment Distribution', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    
    plt.show()


def plot_engagement_metrics(metrics, save_path=None):
    """
    Plot engagement metrics as a bar chart.
    
    Args:
        metrics (dict): Dictionary of engagement metrics
        save_path (str): Optional path to save the figure
    """
    if not metrics:
        return
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    labels = ['Total Likes', 'Total Retweets', 'Avg Likes', 'Avg Retweets']
    values = [
        metrics.get('total_likes', 0),
        metrics.get('total_retweets', 0),
        metrics.get('avg_likes', 0),
        metrics.get('avg_retweets', 0)
    ]
    
    colors = ['#3498db', '#e74c3c', '#2ecc71', '#f39c12']
    
    ax.bar(labels, values, color=colors)
    ax.set_ylabel('Count', fontsize=12)
    ax.set_title('Engagement Metrics', fontsize=14, fontweight='bold')
    
    for i, v in enumerate(values):
        ax.text(i, v + 100, str(int(v)), ha='center', fontsize=11)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    
    plt.show()
