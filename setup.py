#!/usr/bin/env python3
"""
Setup script for Twitter Sentiment Analysis project.

This script sets up the project environment and dependencies.
"""

import os
import sys
import subprocess


def check_python_version():
    """Check if Python version is compatible."""
    required_version = (3, 8)
    current_version = sys.version_info[:2]
    
    if current_version < required_version:
        print(f"Error: Python {required_version[0]}.{required_version[1]} or higher required")
        print(f"Current version: {current_version[0]}.{current_version[1]}")
        return False
    
    print(f"Python version check passed: {current_version[0]}.{current_version[1]}")
    return True


def install_dependencies():
    """Install project dependencies."""
    print("\nInstalling dependencies...")
    
    try:
        import pip
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("Dependencies installed successfully")
        return True
    except Exception as e:
        print(f"Error installing dependencies: {e}")
        return False


def setup_credentials():
    """Set up Twitter API credentials."""
    credentials_file = "twitter_credentials.py"
    template_file = "twitter_credentials.py.template"
    
    if os.path.exists(credentials_file):
        print("\nTwitter credentials file already exists")
        return True
    
    if not os.path.exists(template_file):
        print(f"\nTemplate file {template_file} not found")
        return False
    
    print(f"\nCopying {template_file} to {credentials_file}")
    print("Please edit the credentials file with your Twitter API keys")
    
    with open(template_file, 'r') as template:
        content = template.read()
    
    with open(credentials_file, 'w') as cred_file:
        cred_file.write(content)
    
    return True


def create_directories():
    """Create necessary project directories."""
    directories = ["output", "data"]
    
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"Created directory: {directory}")
        else:
            print(f"Directory already exists: {directory}")
    
    return True


def check_dependencies():
    """Check if required packages are installed."""
    required_packages = ["tweepy", "pandas", "numpy", "matplotlib", "seaborn", "textblob", "wordcloud"]
    missing_packages = []
    
    print("\nChecking dependencies...")
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"  {package}: OK")
        except ImportError:
            print(f"  {package}: MISSING")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\nMissing packages: {', '.join(missing_packages)}")
        return False
    
    print("\nAll dependencies are installed")
    return True


def main():
    """Main setup function."""
    print("=" * 60)
    print("Twitter Sentiment Analysis - Setup")
    print("=" * 60)
    
    if not check_python_version():
        sys.exit(1)
    
    if not create_directories():
        print("Error creating directories")
        sys.exit(1)
    
    if not check_dependencies():
        print("\nInstalling missing dependencies...")
        if not install_dependencies():
            print("Warning: Could not install all dependencies")
    
    setup_credentials()
    
    print("\n" + "=" * 60)
    print("Setup complete!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Edit twitter_credentials.py with your API keys")
    print("2. Run: python main.py")
    print("=" * 60)


if __name__ == "__main__":
    main()
