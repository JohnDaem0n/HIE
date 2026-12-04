import tweepy
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv('TWITTER_API_KEY')
API_SECRET = os.getenv('TWITTER_API_SECRET')
ACCESS_TOKEN = os.getenv('TWITTER_ACCESS_TOKEN')
ACCESS_SECRET = os.getenv('TWITTER_ACCESS_SECRET')

# Check if the values are being loaded
assert API_KEY, "TWITTER_API_KEY not found"
assert API_SECRET, "TWITTER_API_SECRET not found"
assert ACCESS_TOKEN, "TWITTER_ACCESS_TOKEN not found"
assert ACCESS_SECRET, "TWITTER_ACCESS_SECRET not found"

auth = tweepy.OAuth1UserHandler(API_KEY, API_SECRET, ACCESS_TOKEN, ACCESS_SECRET)
api = tweepy.API(auth)

def fetch_sentiment_analysis(query: str):
    tweets = api.search_tweets(q=query, count=100)
    sentiments = []
    for tweet in tweets: 
        # Placeholder: Add sentiment analysis logic here
        sentiments.append({'text': tweet.text, 'sentiment': 'neutral'})
    return sentiments