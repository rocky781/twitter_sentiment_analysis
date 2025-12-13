# Twitter API Usage Guide

## Important Note

Twitter API is now a **paid service** (Twitter API v2). Most use cases require a paid subscription through the [Twitter Developer Platform](https://developer.twitter.com/).

## Free Tier Limitations

The free tier (if available) has very limited access:
- Read-only access to a small number of tweets
- No streaming capabilities
- Limited search results

## Getting API Access

1. **Apply for Developer Account**:
   - Go to [Twitter Developer Portal](https://developer.twitter.com/)
   - Create a developer account
   - Verify your email

2. **Create an App**:
   - In the developer portal, create a new app
   - Get your API Key and API Secret Key
   - Generate Access Token and Access Token Secret

3. **Set Up Credentials**:
   - Copy `twitter_credentials.py.template` to `twitter_credentials.py`
   - Fill in your credentials

## Project Structure

```
twitter_sentiment_analysis/
├── twitter_credentials.py     # Your API credentials (create from template)
├── main.py                    # Main entry point
├── cli.py                     # Command line interface
├── run.py                     # Quick runner script
├── setup.py                   # Setup script
├── twitter_client.py          # Twitter API client
├── tweet_analyzer.py          # Tweet analysis
├── sentiment_analyzer.py      # Sentiment analysis (TextBlob)
├── visualize_data.py          # Data visualization
├── wordcloud_generator.py     # Word cloud generation
├── mock_data.py               # Mock data for testing
├── config.py                  # Configuration
├── utils.py                   # Utility functions
├── examples.py                # Usage examples
├── test_sentiment.py          # Unit tests
└── requirements.txt           # Dependencies
```

## Running the Project

### Quick Start (with mock data)

```bash
python run.py
```

### Full Analysis with Mock Data

```bash
python main.py
# Choose option 1
```

### Analyze Real Twitter User

```bash
python main.py
# Choose option 2 and enter username

# Or use CLI
python cli.py analyze-user twitterdev --count 50
```

### Sentiment Analysis

```bash
python cli.py sentiment --use-mock --visualize
```

### Generate Word Cloud

```bash
python cli.py wordcloud --use-mock
```

### Run Tests

```bash
python test_sentiment.py
```

## Dependencies

- tweepy (Twitter API)
- pandas (Data analysis)
- numpy (Numerical computing)
- matplotlib (Visualization)
- seaborn (Statistical graphics)
- textblob (NLP/Sentiment)
- wordcloud (Word cloud generation)

## Troubleshooting

### API Errors

- **401 Unauthorized**: Check your API credentials
- **429 Rate Limited**: Wait and retry
- **403 Forbidden**: Check your API access level

### No Tweets Retrieved

- Ensure credentials are correct
- Check if the username exists
- Try using mock data for testing

## Alternative Approaches

If you don't have paid API access:

1. **Use Mock Data**: The project includes comprehensive mock data
2. **Use Third-Party Datasets**: Download Twitter datasets from Kaggle
3. **Use Academic Access**: Apply for academic research access

## Resources

- [Twitter Developer Documentation](https://developer.twitter.com/en/docs)
- [Tweepy Documentation](https://docs.tweepy.org/)
- [TextBlob Documentation](https://textblob.readthedocs.io/)
