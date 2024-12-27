import tweepy
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv('TWITTER_API_KEY')
API_SECRET = os.getenv('TWITTER_API_SECRET')
ACCESS_TOKEN = os.getenv('TWITTER_ACCESS_TOKEN')
ACCESS_SECRET = os.getenv('TWITTER_ACCESS_SECRET')

auth = tweepy.OAuth1UserHandler(API_KEY, API_SECRET, ACCESS_TOKEN, ACCESS_SECRET)
api = tweepy.API(auth)

def fetch_sentiment_analysis(query: str):
    tweets = api.search_tweets(q=query, count=100)
    sentiments = []
    for tweet in tweets: 
        # Placeholder: Add sentiment analysis logic here
        sentiments.append({'text': tweet.text, 'sentiment': 'neutral'})
    return sentiments