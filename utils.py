"""
Utilities Module

This module provides utility functions for the Twitter sentiment analysis project.
"""

import json
import csv
from datetime import datetime


def save_to_json(data, filename):
    """
    Save data to a JSON file.
    
    Args:
        data: Data to save (must be JSON serializable)
        filename (str): Output filename
        
    Returns:
        bool: True if successful
    """
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"Data saved to {filename}")
        return True
    except Exception as e:
        print(f"Error saving to JSON: {e}")
        return False


def load_from_json(filename):
    """
    Load data from a JSON file.
    
    Args:
        filename (str): Input filename
        
    Returns:
        Loaded data or None if error
    """
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading from JSON: {e}")
        return None


def save_to_csv(data, filename):
    """
    Save data to a CSV file.
    
    Args:
        data (list of dict): List of dictionaries to save
        filename (str): Output filename
        
    Returns:
        bool: True if successful
    """
    if not data:
        print("No data to save")
        return False
    
    try:
        keys = data[0].keys()
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(data)
        print(f"Data saved to {filename}")
        return True
    except Exception as e:
        print(f"Error saving to CSV: {e}")
        return False


def format_timestamp(timestamp):
    """
    Format a timestamp for display.
    
    Args:
        timestamp: datetime object or string
        
    Returns:
        str: Formatted timestamp
    """
    if isinstance(timestamp, str):
        try:
            dt = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
        except:
            return timestamp
    elif isinstance(timestamp, datetime):
        dt = timestamp
    else:
        return str(timestamp)
    
    return dt.strftime("%Y-%m-%d %H:%M:%S")


def print_progress_bar(iteration, total, prefix='', suffix='', length=50, fill='█'):
    """
    Print a progress bar.
    
    Args:
        iteration (int): Current iteration
        total (int): Total iterations
        prefix (str): Prefix string
        suffix (str): Suffix string
        length (int): Bar length
        fill (str): Fill character
    """
    percent = f"{100 * (iteration / float(total)):.1f}"
    filled_length = int(length * iteration // total)
    bar = fill * filled_length + '-' * (length - filled_length)
    print(f'\r{prefix} |{bar}| {percent}% {suffix}', end='')
    
    if iteration == total:
        print()


def truncate_text(text, max_length=100):
    """
    Truncate text to a maximum length.
    
    Args:
        text (str): Text to truncate
        max_length (int): Maximum length
        
    Returns:
        str: Truncated text
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."


def get_timestamp_string():
    """
    Get a formatted timestamp string.
    
    Returns:
        str: Timestamp string
    """
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def create_output_filename(base_name, extension):
    """
    Create an output filename with timestamp.
    
    Args:
        base_name (str): Base name for file
        extension (str): File extension
        
    Returns:
        str: Full filename
    """
    timestamp = get_timestamp_string()
    return f"{base_name}_{timestamp}.{extension}"


def print_section(title):
    """
    Print a section header.
    
    Args:
        title (str): Section title
    """
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def print_subsection(title):
    """
    Print a subsection header.
    
    Args:
        title (str): Subsection title
    """
    print(f"\n--- {title} ---")


def validate_twitter_username(username):
    """
    Validate a Twitter username.
    
    Args:
        username (str): Username to validate
        
    Returns:
        bool: True if valid
    """
    if not username:
        return False
    
    username = username.lstrip('@')
    
    if len(username) < 1 or len(username) > 15:
        return False
    
    if not username.replace('_', '').replace('-', '').isalnum():
        return False
    
    return True
